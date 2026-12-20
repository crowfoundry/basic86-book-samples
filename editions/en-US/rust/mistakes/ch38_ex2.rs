use std::sync::Arc;

fn main() {
    let score = Arc::new(5);
    *score += 1;
}
