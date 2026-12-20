// MISSIONE: Anni bisestili
// PUNTI: 15
// LIBRO: 22
// OBIETTIVO: Stampa su una riga tutti gli anni bisestili dal 1984 al 2028, poi
// quanti sono. Un anno è bisestile se si divide per 4 ma non per 100,
// oppure se si divide per 400.
// ATTESO:
// 1984 1988 1992 1996 2000 2004 2008 2012 2016 2020 2024 2028
// 12 anni bisestili
// FINE
fn e_bisestile(anno: i32) -> bool {
    // TODO: usa la regola completa.
    anno % 4 == 0
}

fn main() {
    println!("{}", e_bisestile(2000));
}
