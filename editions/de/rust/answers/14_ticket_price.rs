fn main() {
    let alter = 9;
    let preis = if alter < 4 {
        0
    } else if alter < 16 {
        250
    } else if alter >= 65 {
        300
    } else {
        500
    };
    println!("Alter {alter}: {preis} c");
    let alter2 = 70;
    let preis2 = if alter2 < 4 { 0 }
        else if alter2 < 16 { 250 }
        else if alter2 >= 65 { 300 }
        else { 500 };
    println!("Alter {alter2}: {preis2} c");
}
