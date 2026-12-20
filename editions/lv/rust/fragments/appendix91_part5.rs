impl Bloda {
    // izsauc ar Bloda::jauna()
    fn jauna() -> Bloda { ... }
    // izsauc ar bloda.ir_pilna()
    fn ir_pilna(&self) -> bool { ... }
    // izsauc ar bloda.pievienot(3)
    fn pievienot(&mut self, n: u32) { ... }
}
enum Luksofors { Sarkans, Dzeltens, Zals }
// viena vērtība: Luksofors::Sarkans
match x { Some(v) => ..., None => ... }
match teksts.parse::<i32>() { Ok(n) => ...,
                              Err(e) => ... }
if let Some(v) = varbut { ... }
