fn main() {
    let mut atrasti: Vec<u32> = Vec::new();
    for n in 1..=50 {
        if n % 7 == 0 {
            atrasti.push(n);
        }
    }
    println!("Atrasti {} skaitļi.", atrasti.len());
    println!("Pirmais ir {}, pēdējais --- {}.",
        atrasti[0], atrasti[atrasti.len() - 1]);
}
