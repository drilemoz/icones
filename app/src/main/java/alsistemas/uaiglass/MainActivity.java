package alsistemas.uaiglass;
import android.app.Activity;
import android.app.AlertDialog;
import android.os.Bundle;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.content.Intent;
import android.text.TextWatcher;
import android.text.Editable;
import android.view.Gravity;
import android.view.View;
import android.view.WindowInsets;
import android.widget.*;
import org.json.*;
import java.io.*;
import java.util.*;
import java.text.Normalizer;

public class MainActivity extends Activity {
    private final ArrayList<Entry> entries = new ArrayList<>();
    private LinearLayout results;
    private TextView count;
    private boolean picking;
    private UpdateCenter updates;
    private String query = "";
    private int lastDay = -1;
    private final android.os.Handler dayHandler = new android.os.Handler(android.os.Looper.getMainLooper());
    private final Runnable dayCheck = new Runnable() {
        @Override public void run() {
            int day = Calendar.getInstance().get(Calendar.DAY_OF_MONTH);
            if (lastDay != day && results != null) render(query);
            dayHandler.postDelayed(this, 30000);
        }
    };
    @Override protected void onStart(){super.onStart();dayHandler.removeCallbacks(dayCheck);dayCheck.run();if(updates!=null)updates.start();}
    @Override protected void onStop(){dayHandler.removeCallbacks(dayCheck);if(updates!=null)updates.stop();super.onStop();}
    @Override protected void onDestroy(){if(updates!=null)updates.destroy();super.onDestroy();}
    private int previewIcon(Entry e){
        if(e.prefix.isEmpty())return e.icon;
        int id=getResources().getIdentifier(e.prefix+Calendar.getInstance().get(Calendar.DAY_OF_MONTH),"drawable",getPackageName());
        return id==0?e.icon:id;
    }
    private static final class Entry {
        final String label, name, prefix, category; final int icon;
        Entry(String l,String n,int i,String p,String c){label=l;name=n;icon=i;prefix=p;category=c;}
    }
    private int dp(float n){return Math.round(n*getResources().getDisplayMetrics().density);}
    private TextView text(String s,int size,int color){TextView t=new TextView(this);t.setText(s);t.setTextSize(size);t.setTextColor(color);return t;}
    private GradientDrawable bg(int color,int corner){GradientDrawable d=new GradientDrawable();d.setColor(color);d.setCornerRadius(dp(corner));return d;}
    private static String norm(String s){return Normalizer.normalize(s,Normalizer.Form.NFD).replaceAll("\\p{M}","").toLowerCase(Locale.ROOT);}
    @Override public void onCreate(Bundle state){
        super.onCreate(state);
        Intent intent=getIntent(); String action=intent.getAction();
        picking="org.adw.launcher.icons.ACTION_PICK_ICON".equals(action)||intent.hasCategory("com.novalauncher.category.CUSTOM_ICON_PICKER");
        try(InputStream in=getAssets().open("catalog.json");ByteArrayOutputStream out=new ByteArrayOutputStream()){
            byte[] b=new byte[4096]; int n; while((n=in.read(b))!=-1)out.write(b,0,n);
            JSONArray arr=new JSONArray(out.toString("UTF-8"));
            for(int i=0;i<arr.length();i++){JSONObject o=arr.getJSONObject(i);String name=o.getString("drawable");int id=getResources().getIdentifier(name,"drawable",getPackageName());if(id!=0)entries.add(new Entry(o.getString("label"),name,id,o.optString("calendarPrefix"),o.optString("category","Essenciais")));}
        }catch(Exception e){android.util.Log.e("UaiGlass","Falha ao ler catálogo",e);}
        LinearLayout root=new LinearLayout(this);root.setOrientation(LinearLayout.VERTICAL);root.setBackgroundColor(0xfff5f6fc);
        root.setPadding(dp(16),dp(12),dp(16),dp(12));
        root.setOnApplyWindowInsetsListener((v,insets)->{
            int left,top,right,bottom;
            if(android.os.Build.VERSION.SDK_INT>=30){android.graphics.Insets bars=insets.getInsets(WindowInsets.Type.systemBars()|WindowInsets.Type.displayCutout());left=bars.left;top=bars.top;right=bars.right;bottom=bars.bottom;}
            else{left=insets.getSystemWindowInsetLeft();top=insets.getSystemWindowInsetTop();right=insets.getSystemWindowInsetRight();bottom=insets.getSystemWindowInsetBottom();}
            v.setPadding(dp(16)+left,dp(12)+top,dp(16)+right,dp(12)+bottom);return insets;});
        int uiFlags=View.SYSTEM_UI_FLAG_LAYOUT_STABLE|View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN|View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION|View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR;
        if(android.os.Build.VERSION.SDK_INT>=27) uiFlags|=View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR;
        getWindow().getDecorView().setSystemUiVisibility(uiFlags);
        TextView title=text(picking?"Escolher ícone":"Uai Glass",30,0xff171a2d);title.setTypeface(null,Typeface.BOLD);root.addView(title);
        TextView sub=text("AL Sistemas  ·  "+entries.size()+" ícones  ·  v"+BuildConfig.VERSION_NAME,13,0xff59627a);root.addView(sub);
        if(!picking){Button help=new Button(this);help.setAllCaps(false);help.setText("Como aplicar o pacote");help.setOnClickListener(v->new AlertDialog.Builder(this).setTitle("Como aplicar").setMessage("Abra as configurações do seu launcher e procure Aparência, Ícones ou Pacote de ícones. Selecione Uai Glass. Para aplicativos não associados, use a seleção manual do launcher quando disponível. A compatibilidade depende do launcher instalado.").setPositiveButton("OK",null).show());root.addView(help);updates=new UpdateCenter(this);Button update=new Button(this);update.setAllCaps(false);update.setText("Atualizações");update.setOnClickListener(v->updates.show());root.addView(update); }
        EditText search=new EditText(this);search.setSingleLine(true);search.setTextSize(15);search.setHint("Pesquisar ícones");search.setContentDescription("Pesquisar ícones");search.setPadding(dp(16),0,dp(16),0);search.setBackground(bg(Color.WHITE,20));LinearLayout.LayoutParams sp=new LinearLayout.LayoutParams(-1,dp(52));sp.topMargin=dp(12);root.addView(search,sp);
        count=text("",13,0xff59627a);count.setPadding(0,dp(10),0,dp(8));root.addView(count);
        ScrollView scroll=new ScrollView(this);scroll.setFillViewport(true);results=new LinearLayout(this);results.setOrientation(LinearLayout.VERTICAL);scroll.addView(results);root.addView(scroll,new LinearLayout.LayoutParams(-1,0,1));
        setContentView(root);root.setFocusableInTouchMode(true);root.requestFocus();
        search.addTextChangedListener(new TextWatcher(){public void beforeTextChanged(CharSequence s,int st,int c,int a){}public void onTextChanged(CharSequence s,int st,int b,int c){render(s.toString());}public void afterTextChanged(Editable e){}});render("");
    }
    private void render(String q){
        query=q;lastDay=Calendar.getInstance().get(Calendar.DAY_OF_MONTH);
        results.removeAllViews();ArrayList<Entry> filtered=new ArrayList<>();for(Entry e:entries)if(norm(e.label).contains(norm(q))||norm(e.name).contains(norm(q))||norm(e.category).contains(norm(q)))filtered.add(e);
        count.setText(filtered.size()+" de "+entries.size()+" ícones");
        if(filtered.isEmpty()){results.addView(text("Nenhum ícone encontrado.",16,0xff59627a));return;}
        int cols=Math.max(3,Math.min(6,getResources().getConfiguration().screenWidthDp/100));
        for(int i=0;i<filtered.size();i+=cols){LinearLayout row=new LinearLayout(this);row.setOrientation(LinearLayout.HORIZONTAL);results.addView(row);
            for(int j=0;j<cols;j++){LinearLayout cell=new LinearLayout(this);cell.setOrientation(LinearLayout.VERTICAL);cell.setGravity(Gravity.CENTER);cell.setPadding(dp(4),dp(8),dp(4),dp(8));row.addView(cell,new LinearLayout.LayoutParams(0,-2,1));if(i+j>=filtered.size())continue;
                Entry e=filtered.get(i+j);ImageView icon=new ImageView(this);icon.setImageResource(previewIcon(e));icon.setScaleType(ImageView.ScaleType.FIT_CENTER);icon.setContentDescription(e.label);cell.addView(icon,new LinearLayout.LayoutParams(dp(68),dp(68)));TextView name=text(e.label,12,0xff25283d);name.setGravity(Gravity.CENTER);name.setMaxLines(2);cell.addView(name,new LinearLayout.LayoutParams(-1,-2));cell.setOnClickListener(v->select(e));}
        }
    }
    private void select(Entry e){
        if(picking){Intent data=new Intent();data.putExtra(Intent.EXTRA_SHORTCUT_ICON_RESOURCE,Intent.ShortcutIconResource.fromContext(this,e.icon));data.putExtra("icon",e.name);setResult(RESULT_OK,data);finish();return;}
        ImageView image=new ImageView(this);image.setImageResource(previewIcon(e));image.setScaleType(ImageView.ScaleType.FIT_CENTER);image.setPadding(dp(32),dp(16),dp(32),dp(16));image.setMinimumHeight(dp(200));new AlertDialog.Builder(this).setTitle(e.label).setView(image).setMessage(e.category+" · Uai Glass"+(e.prefix.isEmpty()?"":"\nData dinâmica quando o launcher é compatível.")).setPositiveButton("Fechar",null).show();
    }
}
