fn main() {
    let temps = [37, 30, 41, 46, 43, 52, 36];
    let mut coldest = 0;
    let mut warmest = 0;
    let mut sum = 0;
    for i in 0..temps.len() {
        sum += temps[i];
        if temps[i] < temps[coldest] {
            coldest = i;
        }
        if temps[i] > temps[warmest] {
            warmest = i;
        }
    }
    let average = sum / 7;
    println!("Coldest: day {} with {} °F",
        coldest + 1, temps[coldest]);
    println!("Warmest: day {} with {} °F",
        warmest + 1, temps[warmest]);
    println!("Average: {average} °F");
    print!("Warmer than average:");
    for i in 0..temps.len() {
        if temps[i] > average {
            print!(" day {}", i + 1);
        }
    }
    println!();
}
