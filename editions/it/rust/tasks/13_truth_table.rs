// MISSIONE: Tavola di verità
// PUNTI: 10
// LIBRO: 14
// OBIETTIVO: Stampa la tabella di && e || per ogni coppia di true e false,
// allineata come nell'output atteso.
// ATTESO:
// a     b     e     o
// true  true  true  true
// true  false false  true
// false true  false  true
// false false false  false
// FINE
fn main() {
    let t = true;
    let f = false;
    println!("a     b     e     o");
    println!("{t}  {t}  {}  {}", t && t, t || t);
    // TODO: le altre tre righe.
    println!("{f}", );
}
