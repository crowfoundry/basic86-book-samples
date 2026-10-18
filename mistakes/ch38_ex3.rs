// A mistake on purpose, from chapter 38, "Sharing safely", page 151.
// The ZM-801 refused to run it. Real Rust compiles it, but the program
// then waits for itself forever: press Ctrl+C to stop it.

use std::sync::Mutex;

fn main() {
    let sheet = Mutex::new(0);
    let mut first = sheet.lock().unwrap();
    let mut second = sheet.lock().unwrap();
    *first += 1;
    *second += 1;
}
