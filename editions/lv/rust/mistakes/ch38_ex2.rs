use std::sync::Arc;

fn main() {
    let punktu_skaits = Arc::new(5);
    *punktu_skaits += 1;
}
