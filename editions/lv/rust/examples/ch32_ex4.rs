fn atrast(
    saraksts: &Vec<u32>,
    n: u32,
) -> Option<usize> {
    for i in 0..saraksts.len() {
        if saraksts[i] == n {
            return Some(i);
        }
    }
    None
}

fn main() {
    let skapisi: Vec<u32> = vec![14, 9, 27];
    match atrast(&skapisi, 9) {
        Some(i) => println!("Skapis 9 ir {i}. vietā."),
        None => println!("Skapja 9 nav."),
    }
    match atrast(&skapisi, 5) {
        Some(i) => println!("Skapis 5 ir {i}. vietā."),
        None => println!("Skapja 5 nav."),
    }
}
