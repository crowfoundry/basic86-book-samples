// UZDEVUMS: Godīgā uzskaite
// PUNKTI: 30
// GRĀMATA: 38
// MĒRĶIS: Četri pavedieni sadala skaitļus no 1 līdz 2000 (katram 500). Katru 7
// daudzkārtni pieskaita vienai kopīgai summai, katru 13 daudzkārtni
// otrai, un abas glabājas Arc<Mutex<...>>. Pēc join izvadi abas summas.
// SAGAIDĀMS:
// Skaitļa 7 daudzkārtņu summa: 285285
// Skaitļa 13 daudzkārtņu summa: 153153
// BEIGAS
use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let septinieki = Arc::new(Mutex::new(0));
    // TODO: otra summa, četri pavedieni ar Arc kopijām, un 13 daudzkārtņi.
    let s = Arc::clone(&septinieki);
    let palidzis = thread::spawn(move || {
        for n in 1..=500 {
            if n % 7 == 0 {
                let mut kopa = s.lock().unwrap();
                *kopa += n;
            }
        }
    });
    palidzis.join().unwrap();
    println!("Skaitļa 7 daudzkārtņu summa: {}", *septinieki.lock().unwrap());
}
