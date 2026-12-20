fn baitu_garums(teksts: &String) -> usize {
    teksts.len()
}

fn main() {
    let vards = String::from("Laura");
    let n = baitu_garums(&vards);
    println!("Vārdā {vards} ir {n} baiti.");
}
