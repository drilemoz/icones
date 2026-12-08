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
    private final Map<String,String> componentIcons = new HashMap<>();
    private final Map<String,Set<String>> packageIcons = new HashMap<>();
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
            for(int i=0;i<arr.length();i++){JSONObject o=arr.getJSONObject(i);String name=o.getString("drawable");int id=getResources().getIdentifier(name,"drawable",getPackageName());if(id!=0){entries.add(new Entry(o.getString("label"),name,id,o.optString("calendarPrefix"),o.optString("category","Essenciais")));JSONArray components=o.optJSONArray("components");if(components!=null)for(int j=0;j<components.length();j++){String value=components.getString(j);android.content.ComponentName cn=android.content.ComponentName.unflattenFromString(value);if(cn!=null){componentIcons.put(cn.flattenToString(),name);Set<String> mapped=packageIcons.get(cn.getPackageName());if(mapped==null){mapped=new HashSet<>();packageIcons.put(cn.getPackageName(),mapped);}mapped.add(name);}}}}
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
        if(!picking){Button help=new Button(this);help.setAllCaps(false);help.setText("Como aplicar o pacote");help.setOnClickListener(v->new AlertDialog.Builder(this).setTitle("Como aplicar").setMessage("Abra as configurações do seu launcher e procure Aparência, Ícones ou Pacote de ícones. Selecione Uai Glass. Para aplicativos não associados, use a seleção manual do launcher quando disponível. A compatibilidade depende do launcher instalado.").setPositiveButton("OK",null).show());root.addView(help);updates=new UpdateCenter(this);Button update=new Button(this);update.setAllCaps(false);update.setText("Atualizações");update.setOnClickListener(v->updates.show());root.addView(update); Button diagnostic=new Button(this);diagnostic.setAllCaps(false);diagnostic.setText("Diagnóstico de ícones");diagnostic.setOnClickListener(v->showDiagnostics());root.addView(diagnostic); }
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
                Entry e=filtered.get(i+j);ImageView icon=new ImageView(this);setThumbnail(icon,previewIcon(e));icon.setScaleType(ImageView.ScaleType.FIT_CENTER);icon.setContentDescription(e.label);cell.addView(icon,new LinearLayout.LayoutParams(dp(68),dp(68)));TextView name=text(e.label,12,0xff25283d);name.setGravity(Gravity.CENTER);name.setMaxLines(2);cell.addView(name,new LinearLayout.LayoutParams(-1,-2));cell.setOnClickListener(v->select(e));}
        }
    }
    // Full resolution resources remain available to the external launcher.
    private void setThumbnail(ImageView view,int resource){
        android.graphics.BitmapFactory.Options options=new android.graphics.BitmapFactory.Options();
        options.inScaled=false;options.inSampleSize=1;
        int target=Math.max(1,dp(68));
        while(512/(options.inSampleSize*2)>=target)options.inSampleSize*=2;
        android.graphics.Bitmap bitmap=android.graphics.BitmapFactory.decodeResource(getResources(),resource,options);
        if(bitmap!=null)view.setImageBitmap(bitmap);else view.setImageResource(resource);
    }
    private void showDiagnostics(){
        Intent intent=new Intent(Intent.ACTION_MAIN);intent.addCategory(Intent.CATEGORY_LAUNCHER);
        android.content.pm.PackageManager pm=getPackageManager();
        List<android.content.pm.ResolveInfo> apps=pm.queryIntentActivities(intent,0);
        ArrayList<DiagnosticReport.Row> rows=new ArrayList<>();Set<String> seen=new HashSet<>();
        for(android.content.pm.ResolveInfo app:apps){
            if(app.activityInfo==null)continue;
            android.content.ComponentName cn=new android.content.ComponentName(app.activityInfo.packageName,app.activityInfo.name);
            String full=cn.flattenToString();if(!seen.add(full))continue;
            rows.add(new DiagnosticReport.Row(app.loadLabel(pm).toString(),full,componentIcons.get(full),packageIcons.get(cn.getPackageName())));
        }
        new DiagnosticScreen(new DiagnosticReport(rows)).show();
    }
    private void copyDiagnostic(String title,String value){
        android.content.ClipboardManager clipboard=(android.content.ClipboardManager)getSystemService(CLIPBOARD_SERVICE);
        if(clipboard!=null){clipboard.setPrimaryClip(android.content.ClipData.newPlainText(title,value));Toast.makeText(this,"Copiado",Toast.LENGTH_SHORT).show();}
    }
    private final class DiagnosticScreen {
        private final DiagnosticReport report;
        private final android.app.Dialog dialog=new android.app.Dialog(MainActivity.this,android.R.style.Theme_Material_Light_NoActionBar);
        private final ArrayList<DiagnosticReport.Row> visible=new ArrayList<>();
        private final DiagnosticReport.Status[] modes={null,DiagnosticReport.Status.MISSING,DiagnosticReport.Status.PARTIAL,DiagnosticReport.Status.EXACT};
        private int selected;
        private String searchQuery="";
        private TextView empty,caption;
        private ListView list;
        private BaseAdapter adapter;
        DiagnosticScreen(DiagnosticReport report){this.report=report;selected=report.pending()>0?0:3;}
        private Button action(String label,boolean primary){
            Button b=new Button(MainActivity.this);b.setAllCaps(false);b.setText(label);b.setTextSize(13);
            b.setMinHeight(dp(48));b.setMinimumHeight(dp(48));b.setPadding(dp(8),dp(4),dp(8),dp(4));
            b.setTextColor(primary?Color.WHITE:0xff315fc5);b.setBackground(bg(primary?0xff315fc5:0xffe8eefb,12));return b;
        }
        private void refresh(){
            visible.clear();visible.addAll(report.filter(modes[selected],searchQuery));adapter.notifyDataSetChanged();
            caption.setText(visible.size()+" resultados • toque para ver detalhes");
            empty.setText(report.rows.isEmpty()?"Nenhum aplicativo lançável encontrado.":!searchQuery.trim().isEmpty()?"Nenhum resultado nesta categoria.":selected==0?"Nenhuma pendência. Todos os componentes encontrados têm associação exata.":"Nenhum aplicativo nesta categoria.");
            list.setSelection(0);
        }
        void show(){
            LinearLayout root=new LinearLayout(MainActivity.this);root.setOrientation(LinearLayout.VERTICAL);root.setBackgroundColor(0xfff5f6fc);
            root.setPadding(dp(16),dp(12),dp(16),dp(12));
            root.setOnApplyWindowInsetsListener((v,insets)->{
                int l,t,r,b;if(android.os.Build.VERSION.SDK_INT>=30){android.graphics.Insets i=insets.getInsets(WindowInsets.Type.systemBars()|WindowInsets.Type.displayCutout()|WindowInsets.Type.ime());l=i.left;t=i.top;r=i.right;b=i.bottom;}
                else{l=insets.getSystemWindowInsetLeft();t=insets.getSystemWindowInsetTop();r=insets.getSystemWindowInsetRight();b=insets.getSystemWindowInsetBottom();}
                v.setPadding(dp(16)+l,dp(12)+t,dp(16)+r,dp(12)+b);return insets;
            });
            LinearLayout header=new LinearLayout(MainActivity.this);header.setGravity(Gravity.CENTER_VERTICAL);
            TextView title=text("Diagnóstico de ícones",22,0xff171a2d);title.setTypeface(null,Typeface.BOLD);header.addView(title,new LinearLayout.LayoutParams(0,-2,1));
            Button close=action("Fechar",false);close.setOnClickListener(v->dialog.dismiss());header.addView(close,new LinearLayout.LayoutParams(-2,dp(48)));root.addView(header);
            TextView total=text(report.rows.size()+" componentes encontrados",14,0xff59627a);total.setPadding(0,dp(8),0,dp(10));root.addView(total);
            LinearLayout stats=new LinearLayout(MainActivity.this);stats.setOrientation(LinearLayout.HORIZONTAL);
            String[] labels={"Com ícone","Revisar","Sem ícone"};int[] values={report.count(DiagnosticReport.Status.EXACT),report.count(DiagnosticReport.Status.PARTIAL),report.count(DiagnosticReport.Status.MISSING)};int[] colors={0xff167445,0xff8a5800,0xffb12635};
            for(int i=0;i<3;i++){
                LinearLayout tile=new LinearLayout(MainActivity.this);tile.setOrientation(LinearLayout.VERTICAL);tile.setGravity(Gravity.CENTER);tile.setPadding(dp(4),dp(10),dp(4),dp(10));tile.setBackground(bg(Color.WHITE,14));
                TextView number=text(String.valueOf(values[i]),24,colors[i]);number.setTypeface(null,Typeface.BOLD);tile.addView(number);
                TextView label=text(labels[i],12,0xff25283d);label.setGravity(Gravity.CENTER);tile.addView(label);
                LinearLayout.LayoutParams tileParams=new LinearLayout.LayoutParams(0,-2,1);if(i>0)tileParams.leftMargin=dp(6);stats.addView(tile,tileParams);
            }
            root.addView(stats);
            Spinner filter=new Spinner(MainActivity.this);filter.setContentDescription("Filtrar situação dos ícones");
            String[] options={"Pendências ("+report.pending()+")","Sem ícone ("+values[2]+")","Revisar associação ("+values[1]+")","Com ícone ("+values[0]+")"};
            ArrayAdapter<String> choices=new ArrayAdapter<>(MainActivity.this,android.R.layout.simple_spinner_item,options);choices.setDropDownViewResource(android.R.layout.simple_spinner_dropdown_item);filter.setAdapter(choices);filter.setSelection(selected);
            LinearLayout.LayoutParams fp=new LinearLayout.LayoutParams(-1,dp(48));fp.topMargin=dp(8);root.addView(filter,fp);
            EditText search=new EditText(MainActivity.this);search.setSingleLine(true);search.setTextSize(15);search.setHint("Pesquisar aplicativo");search.setContentDescription("Pesquisar aplicativo no diagnóstico");search.setPadding(dp(12),0,dp(12),0);search.setBackground(bg(Color.WHITE,14));root.addView(search,new LinearLayout.LayoutParams(-1,dp(48)));
            caption=text("",12,0xff59627a);caption.setPadding(0,dp(8),0,dp(6));root.addView(caption);
            FrameLayout frame=new FrameLayout(MainActivity.this);list=new ListView(MainActivity.this);list.setDivider(new android.graphics.drawable.ColorDrawable(0xffe5e9f1));list.setDividerHeight(dp(1));
            empty=text("",15,0xff59627a);empty.setGravity(Gravity.CENTER);empty.setPadding(dp(16),dp(12),dp(16),dp(12));frame.addView(list,new FrameLayout.LayoutParams(-1,-1));frame.addView(empty,new FrameLayout.LayoutParams(-1,-1));root.addView(frame,new LinearLayout.LayoutParams(-1,0,1));
            adapter=new BaseAdapter(){
                public int getCount(){return visible.size();}public Object getItem(int p){return visible.get(p);}public long getItemId(int p){return p;}
                public View getView(int p,View old,android.view.ViewGroup parent){
                    LinearLayout cell;TextView name,state;
                    if(old==null){cell=new LinearLayout(MainActivity.this);cell.setOrientation(LinearLayout.VERTICAL);cell.setPadding(dp(12),dp(10),dp(12),dp(10));cell.setBackgroundColor(Color.WHITE);name=text("",16,0xff25283d);name.setTypeface(null,Typeface.BOLD);state=text("",12,0xff59627a);cell.addView(name);cell.addView(state);}
                    else{cell=(LinearLayout)old;name=(TextView)cell.getChildAt(0);state=(TextView)cell.getChildAt(1);}
                    DiagnosticReport.Row row=visible.get(p);name.setText(row.label);state.setText(row.status==DiagnosticReport.Status.EXACT?"Com ícone":row.status==DiagnosticReport.Status.PARTIAL?"Atividade diferente — revisar":"Sem associação");state.setTextColor(row.status==DiagnosticReport.Status.EXACT?0xff167445:row.status==DiagnosticReport.Status.PARTIAL?0xff8a5800:0xffb12635);return cell;
                }
            };
            list.setAdapter(adapter);list.setEmptyView(empty);
            list.setOnItemClickListener((parent,view,pos,id)->{
                DiagnosticReport.Row row=visible.get(pos);TextView detail=text(row.component+"\n\n"+row.detail,14,0xff25283d);detail.setTextIsSelectable(true);detail.setPadding(dp(20),dp(16),dp(20),dp(16));ScrollView detailScroll=new ScrollView(MainActivity.this);detailScroll.addView(detail);
                new AlertDialog.Builder(MainActivity.this).setTitle(row.label).setView(detailScroll).setNeutralButton("Copiar dados",(d,w)->copyDiagnostic(row.label,row.line())).setPositiveButton("Fechar",null).show();
            });
            LinearLayout footer=new LinearLayout(MainActivity.this);footer.setPadding(0,dp(8),0,0);
            Button pending=action("Copiar pendências",true);pending.setEnabled(report.pending()>0);pending.setAlpha(report.pending()>0?1f:0.5f);pending.setOnClickListener(v->copyDiagnostic("Pendências Uai Glass",report.export(BuildConfig.VERSION_NAME,true)));footer.addView(pending,new LinearLayout.LayoutParams(0,dp(52),1));
            Button all=action("Copiar tudo",false);all.setOnClickListener(v->copyDiagnostic("Diagnóstico Uai Glass",report.export(BuildConfig.VERSION_NAME,false)));LinearLayout.LayoutParams ap=new LinearLayout.LayoutParams(0,dp(52),1);ap.leftMargin=dp(8);footer.addView(all,ap);root.addView(footer);
            filter.setOnItemSelectedListener(new AdapterView.OnItemSelectedListener(){public void onItemSelected(AdapterView<?> a,View v,int p,long id){selected=p;refresh();}public void onNothingSelected(AdapterView<?> a){}});
            search.addTextChangedListener(new TextWatcher(){public void beforeTextChanged(CharSequence s,int st,int c,int a){}public void onTextChanged(CharSequence s,int st,int b,int c){searchQuery=s.toString();refresh();}public void afterTextChanged(Editable e){}});
            dialog.setContentView(root);root.setFocusableInTouchMode(true);root.requestFocus();refresh();
            dialog.show();android.view.Window win=dialog.getWindow();if(win!=null){win.setLayout(-1,-1);win.setSoftInputMode(android.view.WindowManager.LayoutParams.SOFT_INPUT_ADJUST_RESIZE|android.view.WindowManager.LayoutParams.SOFT_INPUT_STATE_ALWAYS_HIDDEN);int flags=View.SYSTEM_UI_FLAG_LAYOUT_STABLE|View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN|View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION|View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR;if(android.os.Build.VERSION.SDK_INT>=27)flags|=View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR;win.getDecorView().setSystemUiVisibility(flags);root.requestApplyInsets();}
        }
    }
    private void select(Entry e){
        if(picking){Intent data=new Intent();data.putExtra(Intent.EXTRA_SHORTCUT_ICON_RESOURCE,Intent.ShortcutIconResource.fromContext(this,e.icon));data.putExtra("icon",e.name);setResult(RESULT_OK,data);finish();return;}
        ImageView image=new ImageView(this);image.setImageResource(previewIcon(e));image.setScaleType(ImageView.ScaleType.FIT_CENTER);image.setPadding(dp(32),dp(16),dp(32),dp(16));image.setMinimumHeight(dp(200));new AlertDialog.Builder(this).setTitle(e.label).setView(image).setMessage(e.category+" · Uai Glass"+(e.prefix.isEmpty()?"":"\nData dinâmica quando o launcher é compatível.")).setPositiveButton("Fechar",null).show();
    }
}
