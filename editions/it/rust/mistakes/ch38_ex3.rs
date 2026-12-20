use std::sync::Mutex;

fn main() {
    let foglio = Mutex::new(0);
    let mut primo = foglio.lock().unwrap();
    let mut secondo = foglio.lock().unwrap();
    *primo += 1;
    *secondo += 1;
}
