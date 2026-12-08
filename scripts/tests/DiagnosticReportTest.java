package alsistemas.uaiglass;
import java.util.*;
final class DiagnosticReportTest {
    private static void check(boolean ok,String msg){if(!ok)throw new AssertionError(msg);}
    public static void main(String[] args){
        DiagnosticReport.Row exact=new DiagnosticReport.Row("Câmera","cam/cam.Main","glass_camera",Collections.singleton("glass_camera"));
        DiagnosticReport.Row partial=new DiagnosticReport.Row("Magalu","ml/ml.Other",null,Collections.singleton("glass_magalu"));
        DiagnosticReport.Row missing=new DiagnosticReport.Row("Rádio FM","radio/radio.Main",null,null);
        DiagnosticReport r=new DiagnosticReport(Arrays.asList(missing,partial,exact));
        check(r.count(DiagnosticReport.Status.EXACT)==1,"exact");check(r.count(DiagnosticReport.Status.PARTIAL)==1,"partial");check(r.count(DiagnosticReport.Status.MISSING)==1,"missing");
        check(r.pending()==2&&r.filter(null,"").size()==2,"pending filter");
        check(r.filter(DiagnosticReport.Status.EXACT,"camera").get(0)==exact,"accent-insensitive search");
        check(r.filter(null,"radio/radio").get(0)==missing,"component search");
        check(r.filter(DiagnosticReport.Status.MISSING,"magalu").isEmpty(),"search must respect category");
        String pending=r.export("1.0.25",true),all=r.export("1.0.25",false);
        check(pending.contains(missing.line())&&pending.contains(partial.line())&&!pending.contains(exact.line()),"pending export excludes exact");
        check(all.contains(exact.line())&&all.contains(partial.line())&&all.contains(missing.line()),"full export");
        check(pending.indexOf("SEM ÍCONE")<pending.indexOf("REVISAR ASSOCIAÇÃO"),"group ordering");
        check(pending.contains("Exatos: 1 | Pacote conhecido: 1 | Sem associação: 1"),"summary");
        DiagnosticReport covered=new DiagnosticReport(Collections.singletonList(exact));
        check(covered.pending()==0&&covered.filter(null,"").isEmpty()&&covered.export("1.0.25",true).contains("Nenhuma pendência"),"all covered");
        check(new DiagnosticReport(Collections.emptyList()).rows.isEmpty(),"empty input");
        System.out.println("Diagnóstico: 13 verificações de classificação, busca e exportação aprovadas.");
    }
}
