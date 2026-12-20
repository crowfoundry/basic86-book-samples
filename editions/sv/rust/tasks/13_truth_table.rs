// UPPGIFT: Sanningstabell
// POÄNG: 10
// BOK: 14
// MÅL: Skriv ut tabellen för && och || för varje par av true och false,
// uppställd som i FÖRVÄNTAT.
// FÖRVÄNTAT:
// a     b     och   eller
// true  true  true  true
// true  false false  true
// false true  false  true
// false false false  false
// SLUT
fn main() {
    let t = true;
    let f = false;
    println!("a     b     och   eller");
    println!("{t}  {t}  {}  {}", t && t, t || t);
    // TODO: de andra tre raderna.
    println!("{f}", );
}
