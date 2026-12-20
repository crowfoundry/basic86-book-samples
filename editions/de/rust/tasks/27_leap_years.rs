// AUFGABE: Schaltjahre
// PUNKTE: 15
// BUCH: 22
// ZIEL: Gib alle Schaltjahre von 1984 bis 2028 auf einer Zeile aus und dann,
// wie viele es waren. Ein Jahr ist ein Schaltjahr, wenn es durch 4
// teilbar ist, aber nicht durch 100, oder wenn es durch 400 teilbar ist.
// ERWARTET:
// 1984 1988 1992 1996 2000 2004 2008 2012 2016 2020 2024 2028
// 12 Schaltjahre
// ENDE
fn ist_schaltjahr(jahr: i32) -> bool {
    // TODO: Nimm die ganze Regel.
    jahr % 4 == 0
}

fn main() {
    println!("{}", ist_schaltjahr(2000));
}
