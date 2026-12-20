fn main() {
    let kekse = 2;
    let gewuenscht = 3;
    if kekse >= gewuenscht {
        println!("Genug Kekse für Option.");
    } else {
        let fehlen = gewuenscht - kekse;
        println!("Kauf noch {fehlen} Kekse.");
    }
}
