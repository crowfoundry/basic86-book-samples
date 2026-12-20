use std::thread;

fn main() {
    let mut poignees = Vec::new();
    for partie in 0..4 {
        let poignee = thread::spawn(move || {
            let premier = partie * 2500 + 1;
            let mut somme: u64 = 0;
            for n in premier..=premier + 2499 {
                somme += n;
            }
            somme
        });
        poignees.push(poignee);
    }
    let mut total = 0;
    for h in poignees {
        total += h.join().unwrap();
    }
    println!("Les quatre fils disent : {total}");
}
