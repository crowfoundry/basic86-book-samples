fn main() {
    let edad = 9;
    let precio = if edad < 4 {
        0
    } else if edad < 16 {
        250
    } else if edad >= 65 {
        300
    } else {
        500
    };
    println!("Edad {edad}: {precio} c");
    let edad2 = 70;
    let precio2 = if edad2 < 4 { 0 }
        else if edad2 < 16 { 250 }
        else if edad2 >= 65 { 300 }
        else { 500 };
    println!("Edad {edad2}: {precio2} c");
}
