use std::sync::Mutex;

fn main() {
    let sheet = Mutex::new(0);
    let mut first = sheet.lock().unwrap();
    let mut second = sheet.lock().unwrap();
    *first += 1;
    *second += 1;
}
