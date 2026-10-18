fn print_part(
    value: u32,
    unit: u32,
    symbol: &str,
) -> u32 {
    let mut left = value;
    while left >= unit {
        print!("{symbol}");
        left -= unit;
    }
    left
}

fn roman(n: u32) {
    let mut left = n;
    left = print_part(left, 10, "X");
    left = print_part(left, 9, "IX");
    left = print_part(left, 5, "V");
    left = print_part(left, 4, "IV");
    print_part(left, 1, "I");
}

fn main() {
    for n in 1..=20 {
        print!("{n} = ");
        roman(n);
        println!();
    }
}
