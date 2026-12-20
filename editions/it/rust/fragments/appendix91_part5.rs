impl Ciotola {
    fn nuova() -> Ciotola { ... }
    // si chiama Ciotola::nuova()
    fn e_piena(&self) -> bool { ... }
    // si chiama ciotola.e_piena()
    fn aggiungi(&mut self, n: u32) { ... }
    // si chiama ciotola.aggiungi(3)
}
enum Semaforo { Rosso, Giallo, Verde }
// si scrive Semaforo::Rosso
match x { Some(v) => ..., None => ... }
match testo.parse::<i32>() {
    Ok(n) => ..., Err(e) => ... }
if let Some(v) = forse { ... }
