use std::sync::Arc;

fn main() {
    let punteggio = Arc::new(5);
    *punteggio += 1;
}
