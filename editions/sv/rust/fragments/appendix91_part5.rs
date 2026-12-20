impl Skal {
    fn ny() -> Skal { ... }           // Skal::ny()
    fn ar_full(&self) -> bool { ... } // skal.ar_full()
    fn lagg_till(&mut self, n: u32) { ... }
                              // skal.lagg_till(3)
}
enum Trafikljus { Rod, Gul, Gron }  // Trafikljus::Rod
match x { Some(v) => ..., None => ... }
match text.parse::<i32>() { Ok(n) => ..., Err(e) => ... }
if let Some(v) = kanske { ... }
