use std::sync::Mutex;

fn main() {
    let hoja = Mutex::new(0);
    let mut primero = hoja.lock().unwrap();
    let mut segundo = hoja.lock().unwrap();
    *primero += 1;
    *segundo += 1;
}
