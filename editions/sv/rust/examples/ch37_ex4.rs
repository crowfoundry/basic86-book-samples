use std::thread;

fn main() {
    let mut handtagen = Vec::new();
    for del in 0..4 {
        let handtag = thread::spawn(move || {
            let forsta = del * 2500 + 1;
            let mut summa: u64 = 0;
            for n in forsta..=forsta + 2499 {
                summa += n;
            }
            summa
        });
        handtagen.push(handtag);
    }
    let mut totalt = 0;
    for h in handtagen {
        totalt += h.join().unwrap();
    }
    println!("Fyra trådar säger: {totalt}");
}
