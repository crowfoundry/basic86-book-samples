fn main() {
    let age = 9;
    let price = if age < 4 {
        0
    } else if age < 16 {
        250
    } else if age >= 65 {
        300
    } else {
        500
    };
    println!("Age {age}: {price} c");
    let age2 = 70;
    let price2 = if age2 < 4 { 0 }
        else if age2 < 16 { 250 }
        else if age2 >= 65 { 300 }
        else { 500 };
    println!("Age {age2}: {price2} c");
}
