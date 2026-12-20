fn verifier(essai: i32, secret: i32) {
    if essai < secret {
        println!("{essai} : trop petit");
    } else if essai > secret {
        println!("{essai} : trop grand");
    } else {
        println!("{essai} : trouvé !");
    }
}

fn main() {
    let secret = 43;
    verifier(50, secret);
    verifier(25, secret);
    verifier(37, secret);
    verifier(44, secret);
    verifier(43, secret);
}
