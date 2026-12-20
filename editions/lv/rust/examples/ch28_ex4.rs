fn kliegt(teksts: String) {
    println!("{teksts}!!!");
}

fn main() {
    let vards = String::from("Opcija");
    kliegt(vards.clone());
    println!("{vards} joprojām ir šeit.");
}
