fn main() {
    let temps = [3, -1, 5, 8, 6, 11, 2];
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
    println!("Coldest: day {} with {} degrees",
        coldest + 1, temps[coldest]);
    println!("Warmest: day {} with {} degrees",
        warmest + 1, temps[warmest]);
    println!("Average: {average} degrees");
    print!("Warmer than average:");
    for i in 0..temps.len() {
        if temps[i] > average {
            print!(" day {}", i + 1);
        }
    }
    println!();
}
