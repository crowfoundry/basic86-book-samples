use std::sync::Mutex;

fn main() {
    let blad = Mutex::new(0);
    let mut forsta = blad.lock().unwrap();
    let mut andra = blad.lock().unwrap();
    *forsta += 1;
    *andra += 1;
}
