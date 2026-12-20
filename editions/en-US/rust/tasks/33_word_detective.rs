// TASK: Word detective
// POINTS: 20
// BOOK: 25
// GOAL: Study the sentence one char at a time: count the letters (not spaces),
// the vowels (a e i o u, and the capital O) and the words, and build a
// String of each word's first letter.
// EXPECT:
// Text: Option chases the postman on Tuesdays
// Letters: 32
// Vowels: 12
// Words: 6
// Initials: OctpoT
// END
fn main() {
    let text = String::from("Option chases the postman on Tuesdays");
    let mut letters = 0;
    for c in text.chars() {
        if c != ' ' {
            letters += 1;
        }
    }
    println!("Text: {text}");
    println!("Letters: {letters}");
    // TODO: vowels, words and the initials String.
}
