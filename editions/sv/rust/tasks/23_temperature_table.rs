// UPPGIFT: Temperaturtabell
// POÄNG: 10
// BOK: 21
// MÅL: Skriv en funktion som gör om Celsius till Fahrenheit (C x 9 / 5 + 32)
// och skriv ut en tabell för 0, 10, 20, 30 och 40.
// FÖRVÄNTAT:
// C    F
// 0  32
// 10  50
// 20  68
// 30  86
// 40  104
// SLUT
fn till_fahrenheit(c: i32) -> i32 {
    // TODO: lämna tillbaka rätt tal.
    c
}

fn main() {
    println!("C    F");
    println!("0  {}", till_fahrenheit(0));
}
