fn main() {
    let age = 9;
    let prix = if age < 4 {
        0
    } else if age < 16 {
        250
    } else if age >= 65 {
        300
    } else {
        500
    };
    println!("Âge {age} : {prix} c");
    let age2 = 70;
    let prix2 = if age2 < 4 { 0 }
        else if age2 < 16 { 250 }
        else if age2 >= 65 { 300 }
        else { 500 };
    println!("Âge {age2} : {prix2} c");
}
