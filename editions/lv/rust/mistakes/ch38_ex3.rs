use std::sync::Mutex;

fn main() {
    let lapa = Mutex::new(0);
    let mut pirmais = lapa.lock().unwrap();
    let mut otrais = lapa.lock().unwrap();
    *pirmais += 1;
    *otrais += 1;
}
