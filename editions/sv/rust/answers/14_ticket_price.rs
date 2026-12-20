fn main() {
    let alder = 9;
    let pris = if alder < 4 {
        0
    } else if alder < 16 {
        250
    } else if alder >= 65 {
        300
    } else {
        500
    };
    println!("Ålder {alder}: {pris} c");
    let alder2 = 70;
    let pris2 = if alder2 < 4 { 0 }
        else if alder2 < 16 { 250 }
        else if alder2 >= 65 { 300 }
        else { 500 };
    println!("Ålder {alder2}: {pris2} c");
}
