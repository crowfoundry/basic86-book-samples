fn main() {
    let eta = 9;
    let prezzo = if eta < 4 {
        0
    } else if eta < 16 {
        250
    } else if eta >= 65 {
        300
    } else {
        500
    };
    println!("Età {eta}: {prezzo} c");
    let eta2 = 70;
    let prezzo2 = if eta2 < 4 { 0 }
        else if eta2 < 16 { 250 }
        else if eta2 >= 65 { 300 }
        else { 500 };
    println!("Età {eta2}: {prezzo2} c");
}
