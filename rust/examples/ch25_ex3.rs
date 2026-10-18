fn main() {
    let word = String::from("Option goes out");
    let mut count = 0;
    for c in word.chars() {
        if c == 'o' {
            count += 1;
        }
    }
    println!("The letter o appears {count} times.");
}
