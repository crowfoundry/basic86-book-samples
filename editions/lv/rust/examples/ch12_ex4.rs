fn main() {
    let kopa = 754;
    let minutes = kopa / 60;
    let sekundes = kopa % 60;
    println!(
        "{kopa} sekundes ir {minutes} min {sekundes} s"
    );
    let pedejais_cipars = kopa % 10;
    let bez_pedeja = kopa / 10;
    println!("Pēdējais cipars {}, pārējais {}",
        pedejais_cipars, bez_pedeja);
}
