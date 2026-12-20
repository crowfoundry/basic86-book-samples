fn main() {
    let fraze = String::from("Opcija ož ozolu");
    let mut skaits = 0;
    for c in fraze.chars() {
        if c == 'o' {
            skaits += 1;
        }
    }
    println!("Burts o atkārtojas {skaits} reizes.");
}
