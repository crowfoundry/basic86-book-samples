use std::sync::Arc;

fn main() {
    let punktestand = Arc::new(5);
    *punktestand += 1;
}
