use std::sync::Arc;

fn main() {
    let poangtal = Arc::new(5);
    *poangtal += 1;
}
