fn main() {
    let text = String::from(
        "Option jagt den Postboten am Dienstag",
    );
    let mut buchstaben = 0;
    let mut vokale = 0;
    let mut woerter = 0;
    let mut initialen = String::new();
    let mut neues_wort = true;
    for c in text.chars() {
        if c == ' ' {
            neues_wort = true;
        } else {
            buchstaben += 1;
            if c == 'a' || c == 'e' || c == 'i'
                || c == 'o' || c == 'u' || c == 'O'
            {
                vokale += 1;
            }
            if neues_wort {
                woerter += 1;
                initialen.push(c);
                neues_wort = false;
            }
        }
    }
    println!("Text: {text}");
    println!("Buchstaben: {buchstaben}");
    println!("Vokale: {vokale}");
    println!("Wörter: {woerter}");
    println!("Initialen: {initialen}");
}
