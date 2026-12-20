fn main() {
    let text = String::from(
        "Option jagar brevbäraren på tisdagar",
    );
    let mut bokstaver = 0;
    let mut vokaler = 0;
    let mut orden = 0;
    let mut initialer = String::new();
    let mut nytt_ord = true;
    for c in text.chars() {
        if c == ' ' {
            nytt_ord = true;
        } else {
            bokstaver += 1;
            if c == 'a' || c == 'e' || c == 'i'
                || c == 'o' || c == 'u' || c == 'y'
                || c == 'å' || c == 'ä' || c == 'ö'
                || c == 'O'
            {
                vokaler += 1;
            }
            if nytt_ord {
                orden += 1;
                initialer.push(c);
                nytt_ord = false;
            }
        }
    }
    println!("Text: {text}");
    println!("Bokstäver: {bokstaver}");
    println!("Vokaler: {vokaler}");
    println!("Ord: {orden}");
    println!("Initialer: {initialer}");
}
