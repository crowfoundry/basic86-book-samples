use std::sync::Arc;

fn main() {
    let puntuacion = Arc::new(5);
    *puntuacion += 1;
}
