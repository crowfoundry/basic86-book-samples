fn main() {
    let text = String::from(
        "Option chases the postman on Tuesdays",
    );
    let mut letters = 0;
    let mut vowels = 0;
    let mut words = 0;
    let mut initials = String::new();
    let mut new_word = true;
    for c in text.chars() {
        if c == ' ' {
            new_word = true;
        } else {
            letters += 1;
            if c == 'a' || c == 'e' || c == 'i'
                || c == 'o' || c == 'u' || c == 'O'
            {
                vowels += 1;
            }
            if new_word {
                words += 1;
                initials.push(c);
                new_word = false;
            }
        }
    }
    println!("Text: {text}");
    println!("Letters: {letters}");
    println!("Vowels: {vowels}");
    println!("Words: {words}");
    println!("Initials: {initials}");
}
