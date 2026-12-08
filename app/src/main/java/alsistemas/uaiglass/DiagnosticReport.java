package alsistemas.uaiglass;

import java.util.*;
import java.text.Normalizer;

/** Local-only diagnostic data; package matches never count as exact matches. */
final class DiagnosticReport {
    enum Status { EXACT, PARTIAL, MISSING }
    static final class Row {
        final String label, component, icon;
        final Status status;
        final String detail;
        Row(String label, String component, String icon, Set<String> candidates) {
            this.label=label; this.component=component; this.icon=icon;
            if(icon!=null) { status=Status.EXACT; detail="Exato: "+icon; }
            else if(candidates!=null && !candidates.isEmpty()) { status=Status.PARTIAL; detail="Pacote conhecido, atividade diferente: "+new TreeSet<>(candidates); }
            else { status=Status.MISSING; detail="Sem associação"; }
        }
        String line() { return label+" | "+component+" | "+detail; }
    }
    final List<Row> rows;
    DiagnosticReport(List<Row> input) {
        ArrayList<Row> sorted=new ArrayList<>(input);
        Collections.sort(sorted,(a,b)->{int c=normalize(a.label).compareTo(normalize(b.label));return c!=0?c:a.component.compareTo(b.component);});
        rows=Collections.unmodifiableList(sorted);
    }
    int count(Status status) { int n=0; for(Row r:rows)if(r.status==status)n++;return n; }
    int pending() { return count(Status.PARTIAL)+count(Status.MISSING); }
    static String normalize(String s) { return Normalizer.normalize(s,Normalizer.Form.NFD).replaceAll("\\p{M}","").toLowerCase(Locale.ROOT); }
    List<Row> filter(Status status,String query) {
        String q=normalize(query.trim());ArrayList<Row> out=new ArrayList<>();
        for(Row r:rows)if((status==null?r.status!=Status.EXACT:r.status==status)&&(normalize(r.label).contains(q)||normalize(r.component).contains(q)))out.add(r);
        return out;
    }
    String export(String version, boolean pendingOnly) {
        StringBuilder b=new StringBuilder("Uai Glass ").append(version).append(" — diagnóstico local");
        if(pendingOnly)b.append(" (somente pendências)");
        b.append("\nExatos: ").append(count(Status.EXACT)).append(" | Pacote conhecido: ").append(count(Status.PARTIAL)).append(" | Sem associação: ").append(count(Status.MISSING));
        for(Status s:new Status[]{Status.MISSING,Status.PARTIAL,Status.EXACT}) {
            if(pendingOnly&&s==Status.EXACT)continue;
            if(count(s)==0)continue;
            b.append("\n\n").append(s==Status.MISSING?"SEM ÍCONE":s==Status.PARTIAL?"REVISAR ASSOCIAÇÃO":"COM ÍCONE").append(" (").append(count(s)).append(")");
            for(Row r:rows)if(r.status==s)b.append("\n\n").append(r.line());
        }
        if(pendingOnly&&pending()==0)b.append("\n\nNenhuma pendência encontrada.");
        return b.toString();
    }
}
