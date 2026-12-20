impl Cuenco {
    fn nuevo() -> Cuenco { ... }     // Cuenco::nuevo()
    fn esta_lleno(&self) -> bool { ... }
                                     // c.esta_lleno()
    fn agregar(&mut self, n: u32) { ... }
                                     // c.agregar(3)
}
enum Semaforo { Rojo, Amarillo, Verde }
                                // Semaforo::Rojo
match x { Some(v) => ..., None => ... }
match texto.parse::<i32>() { Ok(n) => ...,
                             Err(e) => ... }
if let Some(v) = quizas { ... }
