impl Bol {
    fn nouveau() -> Bol { ... }
                              // Bol::nouveau()
    fn est_plein(&self) -> bool { ... }
                              // bol.est_plein()
    fn ajouter(&mut self, n: u32) { ... }
                              // bol.ajouter(3)
}
enum Feu { Rouge, Jaune, Vert }     // Feu::Rouge
match x { Some(v) => ..., None => ... }
match texte.parse::<i32>() {
    Ok(n) => ..., Err(e) => ... }
if let Some(v) = peut_etre { ... }
