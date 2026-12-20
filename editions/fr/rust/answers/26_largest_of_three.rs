fn le_plus_grand(a: i32, b: i32, c: i32) -> i32 {
    let mut meilleur = a;
    if b > meilleur {
        meilleur = b;
    }
    if c > meilleur {
        meilleur = c;
    }
    meilleur
}

fn main() {
    println!("{}", le_plus_grand(3, 9, 4));
    println!("{}", le_plus_grand(-5, -2, -8));
    println!("{}", le_plus_grand(7, 7, 1));
}
