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
    if let Some(i) = atrast(&skapisi, 27) {
        println!("27 atrasts {i}. vietā.");
    } else {
        println!("27 nav.");
    }
    let pieci = atrast(&skapisi, 5).unwrap_or(99);
    println!("Skaitļa 5 vieta vai 99: {pieci}");
}
