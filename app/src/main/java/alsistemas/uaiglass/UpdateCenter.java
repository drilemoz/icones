package alsistemas.uaiglass;

import android.app.Activity;
import android.app.AlertDialog;
import android.app.DownloadManager;
import android.content.Context;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageInfo;
import android.content.pm.PackageManager;
import android.database.Cursor;
import android.net.Uri;
import android.os.Build;
import android.os.Environment;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.provider.Settings;
import android.widget.*;
import org.json.JSONObject;
import java.io.*;
import java.net.URL;
import java.net.HttpURLConnection;
import java.security.MessageDigest;
import java.util.Locale;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

/** Public GitHub release metadata, persistent Android DownloadManager queue, explicit install. */
final class UpdateCenter {
    private final Activity a;
    private final SharedPreferences prefs;
    private final DownloadManager dm;
    private final Handler main = new Handler(Looper.getMainLooper());
    private final ExecutorService worker = Executors.newSingleThreadExecutor();
    private AlertDialog dialog;
    private TextView status, details;
    private ProgressBar progress;
    private Button check, download, cancel, install;
    private Release release;
    private long id, lastBytes, lastTime;
    private double speed;
    private boolean checking, verifying, destroyed, started;
    private String message = "Verifique se existe uma nova versão.";
    private int generation;
    private static final String MIME = "application/vnd.android.package-archive";
    private static final class Release {
        final int code; final String version, sha, repo; final long bytes;
        Release(JSONObject o,String r) throws Exception {
            code=o.getInt("versionCode"); version=o.getString("versionName"); sha=o.getString("sha256").toLowerCase(Locale.ROOT); bytes=o.getLong("size"); repo=r;
            if(!"alsistemas.uaiglass".equals(o.getString("packageName")) || code<1 || !version.matches("[0-9]+\\.[0-9]+\\.[0-9]+") || !sha.matches("[a-f0-9]{64}") || bytes<=0 || bytes>300L*1024*1024 || !validRepo(r)) throw new IOException("Metadados inválidos.");
        }
        String file(){return "UaiGlass-"+version+".apk";}
        String url(){return "https://github.com/"+repo+"/releases/download/v"+version+"/"+file();}
        String key(){return repo+":"+code;}
    }
    UpdateCenter(Activity activity){
        a=activity; prefs=a.getSharedPreferences("updates",Context.MODE_PRIVATE); dm=(DownloadManager)a.getSystemService(Context.DOWNLOAD_SERVICE);
        id=prefs.getLong("id",-1);
        try{release=new Release(new JSONObject(prefs.getString("metadata","{}")),prefs.getString("metadataRepo",""));}catch(Exception ignored){release=null;}
        if(release==null || release.code<=BuildConfig.VERSION_CODE){if(id>=0)dm.remove(id); id=-1; release=null; prefs.edit().remove("id").remove("metadata").remove("metadataRepo").apply();}
    }
    private static boolean validRepo(String r){return r.matches("[A-Za-z0-9_-]+/[A-Za-z0-9_.-]+")&&!r.endsWith("/.")&&!r.endsWith("/..");}
    private String repo(){return prefs.getString("repo",BuildConfig.UPDATE_REPOSITORY);}
    private int dp(int n){return Math.round(n*a.getResources().getDisplayMetrics().density);}
    private final Runnable poll=new Runnable(){public void run(){if(started&&!destroyed){refresh();main.postDelayed(this,1000);}}};
    void start(){started=true;main.removeCallbacks(poll);poll.run();if(prefs.getBoolean("auto",false)&&id<0)check(true);}
    void stop(){started=false;main.removeCallbacks(poll);}
    void destroy(){destroyed=true;stop();worker.shutdownNow();if(dialog!=null)dialog.dismiss();}
    void show(){
        if(dialog!=null&&dialog.isShowing())return;
        ScrollView scroll=new ScrollView(a); LinearLayout content=new LinearLayout(a);content.setOrientation(LinearLayout.VERTICAL);content.setPadding(dp(20),dp(10),dp(20),dp(12));scroll.addView(content);
        TextView current=new TextView(a);current.setText("Instalada: "+BuildConfig.VERSION_NAME+" ("+BuildConfig.VERSION_CODE+")\nFonte: "+(repo().isEmpty()?"não configurada":repo()));content.addView(current);
        Button configure=button(content,"Configurar repositório");configure.setOnClickListener(v->configure());
        Switch auto=new Switch(a);auto.setText("Baixar automaticamente ao abrir o app");auto.setChecked(prefs.getBoolean("auto",false));content.addView(auto);auto.setOnCheckedChangeListener((b,on)->{prefs.edit().putBoolean("auto",on).apply();if(on&&id<0)check(true);});
        Switch wifi=new Switch(a);wifi.setText("Somente Wi-Fi para novos downloads");wifi.setChecked(prefs.getBoolean("wifi",true));content.addView(wifi);wifi.setOnCheckedChangeListener((b,on)->prefs.edit().putBoolean("wifi",on).apply());
        status=new TextView(a);status.setTextSize(16);status.setPadding(0,dp(14),0,dp(8));content.addView(status);
        progress=new ProgressBar(a,null,android.R.attr.progressBarStyleHorizontal);progress.setMax(100);content.addView(progress,new LinearLayout.LayoutParams(-1,dp(12)));
        details=new TextView(a);details.setPadding(0,dp(8),0,dp(8));content.addView(details);
        check=button(content,"Verificar atualização");check.setOnClickListener(v->check(false));
        download=button(content,"Baixar / tentar novamente");download.setOnClickListener(v->{if(release==null)check(false);else enqueue();});
        cancel=button(content,"Cancelar download");cancel.setOnClickListener(v->cancel());
        install=button(content,"Verificar e instalar APK");install.setOnClickListener(v->install());
        TextView note=new TextView(a);note.setText("O download pode continuar fora desta tela. A instalação exige confirmação do Android. Cancelar impede novo download automático da mesma versão.");content.addView(note);
        dialog=new AlertDialog.Builder(a).setTitle("Atualizações").setView(scroll).setPositiveButton("Fechar",null).create();dialog.setOnDismissListener(d->{status=null;details=null;progress=null;check=null;download=null;cancel=null;install=null;dialog=null;});dialog.show();refresh();
    }
    private Button button(LinearLayout l,String title){Button b=new Button(a);b.setAllCaps(false);b.setText(title);l.addView(b);return b;}
    private void configure(){
        EditText edit=new EditText(a);edit.setSingleLine(true);edit.setHint("usuario/repositorio");edit.setText(repo());
        AlertDialog d=new AlertDialog.Builder(a).setTitle("Repositório público do GitHub").setMessage("Use o formato proprietário/repositório, sem URL. Não informe tokens.").setView(edit).setNegativeButton("Cancelar",null).setPositiveButton("Salvar",null).create();
        d.setOnShowListener(x->d.getButton(AlertDialog.BUTTON_POSITIVE).setOnClickListener(v->{String r=edit.getText().toString().trim();if(!validRepo(r)){edit.setError("Formato inválido");return;}if(id>=0||verifying){edit.setError("Cancele o download antes de mudar a fonte");return;}generation++;checking=false;release=null;prefs.edit().putString("repo",r).remove("metadata").remove("metadataRepo").remove("suppressed").apply();d.dismiss();if(dialog!=null)dialog.dismiss();show();check(false);}));d.show();
    }
    private void check(boolean automatic){
        if(checking||verifying||id>=0||destroyed)return;
        String r=repo();if(!validRepo(r)){message="Configure um repositório público para verificar atualizações.";refresh();return;}
        checking=true;message="Consultando GitHub…";int ticket=++generation;refresh();
        worker.execute(()->{Release found=null;String error=null;try{
            URL url=new URL("https://github.com/"+r+"/releases/latest/download/update.json");
            HttpURLConnection c=(HttpURLConnection)url.openConnection();c.setConnectTimeout(15000);c.setReadTimeout(15000);c.setRequestProperty("User-Agent","UaiGlass/"+BuildConfig.VERSION_NAME);c.setInstanceFollowRedirects(true);
            try{int response=c.getResponseCode();if(response!=200)throw new IOException("GitHub HTTP "+response+". Confira se existe release pública com update.json.");if(!"https".equals(c.getURL().getProtocol()))throw new IOException("Conexão não segura.");
                try(InputStream in=c.getInputStream();ByteArrayOutputStream out=new ByteArrayOutputStream()){byte[] buf=new byte[4096];int n;while((n=in.read(buf))!=-1){if(out.size()+n>65536)throw new IOException("Metadados muito grandes.");out.write(buf,0,n);}JSONObject o=new JSONObject(out.toString("UTF-8"));found=new Release(o,r);}
            }finally{c.disconnect();}
        }catch(Exception e){error=e.getMessage();if(error==null)error="Falha de conexão.";}
            final Release f=found;final String err=error;main.post(()->{if(destroyed||ticket!=generation)return;checking=false;if(f==null){message="Falha: "+err;refresh();return;}if(f.code<=BuildConfig.VERSION_CODE){release=null;prefs.edit().remove("metadata").remove("metadataRepo").apply();message="Você já possui a versão mais recente.";refresh();return;}release=f;try{JSONObject o=new JSONObject();o.put("packageName",a.getPackageName());o.put("versionCode",f.code);o.put("versionName",f.version);o.put("sha256",f.sha);o.put("size",f.bytes);prefs.edit().putString("metadata",o.toString()).putString("metadataRepo",f.repo).apply();}catch(Exception ignored){}message="Versão "+f.version+" disponível · "+format(f.bytes);refresh();if(automatic&&started&&prefs.getBoolean("auto",false)&&!f.key().equals(prefs.getString("suppressed","")))enqueue();});
        });
    }
    private void enqueue(){
        if(release==null||checking||verifying||destroyed)return;
        if(id>=0){dm.remove(id);id=-1;prefs.edit().remove("id").apply();}
        try{
            DownloadManager.Request req=new DownloadManager.Request(Uri.parse(release.url()));req.setTitle("Uai Glass "+release.version);req.setDescription("Atualização do pacote de ícones");req.setMimeType(MIME);req.setNotificationVisibility(DownloadManager.Request.VISIBILITY_VISIBLE_NOTIFY_COMPLETED);req.setAllowedOverRoaming(false);
            if(prefs.getBoolean("wifi",true))req.setAllowedNetworkTypes(DownloadManager.Request.NETWORK_WIFI);
            req.setDestinationInExternalFilesDir(a,Environment.DIRECTORY_DOWNLOADS,release.file());
            id=dm.enqueue(req);prefs.edit().putLong("id",id).remove("suppressed").apply();lastBytes=0;lastTime=0;speed=0;message="Download solicitado.";
        }catch(Exception e){message="Não foi possível iniciar: "+e.getMessage();}refresh();
    }
    private void cancel(){if(verifying)return;if(id>=0){dm.remove(id);id=-1;}SharedPreferences.Editor e=prefs.edit().remove("id");if(release!=null)e.putString("suppressed",release.key());e.apply();message="Download cancelado. Use tentar novamente para reiniciar.";speed=0;refresh();}
    private static String format(long bytes){if(bytes<1024)return bytes+" B";if(bytes<1024*1024)return String.format(Locale.getDefault(),"%.1f KB",bytes/1024.0);return String.format(Locale.getDefault(),"%.2f MB",bytes/(1024.0*1024));}
    private void refresh(){
        int state=-1,reason=0;long bytes=0,total=release==null?0:release.bytes;String line=message, info="";
        if(id>=0){try(Cursor c=dm.query(new DownloadManager.Query().setFilterById(id))){if(c!=null&&c.moveToFirst()){state=c.getInt(c.getColumnIndexOrThrow(DownloadManager.COLUMN_STATUS));reason=c.getInt(c.getColumnIndexOrThrow(DownloadManager.COLUMN_REASON));bytes=c.getLong(c.getColumnIndexOrThrow(DownloadManager.COLUMN_BYTES_DOWNLOADED_SO_FAR));long t=c.getLong(c.getColumnIndexOrThrow(DownloadManager.COLUMN_TOTAL_SIZE_BYTES));if(t>0)total=t;}else{state=DownloadManager.STATUS_FAILED;line="Download não encontrado.";}}catch(Exception e){state=DownloadManager.STATUS_FAILED;}
            long now=SystemClock.elapsedRealtime();if(state==DownloadManager.STATUS_RUNNING){if(lastTime>0&&now-lastTime>=500){speed=Math.max(0,(bytes-lastBytes)*1000.0/(now-lastTime));lastTime=now;lastBytes=bytes;}else if(lastTime==0){lastTime=now;lastBytes=bytes;}}else{speed=0;lastTime=0;}
            switch(state){case DownloadManager.STATUS_PENDING:line="Aguardando início…";break;case DownloadManager.STATUS_RUNNING:line="Baixando…";break;case DownloadManager.STATUS_PAUSED:line="Aguardando rede ou nova tentativa do Android ("+reason+")";break;case DownloadManager.STATUS_SUCCESSFUL:line="Download concluído. Pronto para verificar e instalar.";break;case DownloadManager.STATUS_FAILED:line="Download falhou ("+reason+"). Tente novamente.";break;default:break;}
            info=(total>0?(int)Math.min(100,Math.max(0,100.0*bytes/total))+"%  ·  ":"")+format(Math.max(0,bytes))+" / "+format(total)+"  ·  "+format((long)speed)+"/s";if(speed>0&&total>bytes)info+="  ·  ~"+(long)Math.ceil((total-bytes)/speed)+" s";
        }
        if(status==null)return;status.setText(verifying?"Verificando integridade do APK…":line);details.setText(info);progress.setProgress(total>0?(int)Math.min(100,Math.max(0,100.0*bytes/total)):0);
        boolean active=id>=0&&state!=DownloadManager.STATUS_FAILED;check.setEnabled(!checking&&!verifying&&id<0);download.setText((id>=0&&state==DownloadManager.STATUS_FAILED)||(release!=null&&release.key().equals(prefs.getString("suppressed","")))?"Tentar novamente":"Baixar atualização");download.setEnabled(!checking&&!verifying&&release!=null&&!active);cancel.setEnabled(id>=0&&!verifying);install.setEnabled(state==DownloadManager.STATUS_SUCCESSFUL&&!verifying);
    }
    private void install(){
        if(id<0||release==null||verifying)return;
        if(Build.VERSION.SDK_INT>=26&&!a.getPackageManager().canRequestPackageInstalls()){try{a.startActivity(new Intent(Settings.ACTION_MANAGE_UNKNOWN_APP_SOURCES,Uri.parse("package:"+a.getPackageName())));Toast.makeText(a,"Autorize a instalação e volte para tocar em instalar.",Toast.LENGTH_LONG).show();}catch(Exception e){Toast.makeText(a,"Não foi possível abrir a permissão.",Toast.LENGTH_LONG).show();}return;}
        final long downloadId=id;final Release target=release;final Uri uri=dm.getUriForDownloadedFile(downloadId);if(uri==null){message="Arquivo indisponível.";refresh();return;}verifying=true;refresh();
        worker.execute(()->{String error=null;try{MessageDigest sha=MessageDigest.getInstance("SHA-256");long bytes=0;try(InputStream in=a.getContentResolver().openInputStream(uri)){if(in==null)throw new IOException("Arquivo indisponível");byte[] buf=new byte[65536];int n;while((n=in.read(buf))!=-1){bytes+=n;if(bytes>target.bytes)throw new IOException("Tamanho incorreto");sha.update(buf,0,n);}}StringBuilder hex=new StringBuilder();for(byte b:sha.digest())hex.append(String.format(Locale.ROOT,"%02x",b&255));if(bytes!=target.bytes||!hex.toString().equals(target.sha))throw new IOException("SHA-256 ou tamanho não corresponde à release.");File dir=a.getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS);if(dir==null)throw new IOException("Armazenamento indisponível");File apk=new File(dir,target.file());PackageInfo pi=a.getPackageManager().getPackageArchiveInfo(apk.getAbsolutePath(),0);if(pi==null||!a.getPackageName().equals(pi.packageName)||(Build.VERSION.SDK_INT>=28?pi.getLongVersionCode():pi.versionCode)!=target.code)throw new IOException("Pacote ou versão incorretos.");}catch(Exception e){error=e.getMessage();if(error==null)error="Falha de integridade.";}
            final String err=error;main.post(()->{if(destroyed)return;verifying=false;if(err!=null){cancel();message="APK rejeitado: "+err;refresh();return;}refresh();try{Intent i=new Intent(Intent.ACTION_VIEW);i.setDataAndType(uri,MIME);i.addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION);a.startActivity(i);}catch(Exception e){Toast.makeText(a,"Instalador indisponível: "+e.getMessage(),Toast.LENGTH_LONG).show();}});
        });
    }
}
