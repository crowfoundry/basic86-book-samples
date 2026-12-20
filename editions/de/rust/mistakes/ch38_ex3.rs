use std::sync::Mutex;

fn main() {
    let zettel = Mutex::new(0);
    let mut erster = zettel.lock().unwrap();
    let mut zweiter = zettel.lock().unwrap();
    *erster += 1;
    *zweiter += 1;
}
