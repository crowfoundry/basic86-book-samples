impl Napf {
    fn neu() -> Napf { ... }         // Napf::neu()
    fn ist_voll(&self) -> bool { ... } // napf.ist_voll()
    fn hinzufuegen(&mut self, n: u32) { ... }
                         // napf.hinzufuegen(3)
}
enum Ampel { Rot, Gelb, Gruen }     // Ampel::Rot
match x { Some(v) => ..., None => ... }
match text.parse::<i32>() { Ok(n) => ..., Err(e) => ... }
if let Some(v) = vielleicht { ... }
