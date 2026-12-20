use std::sync::Mutex;

fn main() {
    let feuille = Mutex::new(0);
    let mut premier = feuille.lock().unwrap();
    let mut deuxieme = feuille.lock().unwrap();
    *premier += 1;
    *deuxieme += 1;
}
