fn main() {
    let mut liste_prix: Vec<u32> = vec![120, 85, 240];
    let premier = &liste_prix[0];
    liste_prix.push(99);
    println!("Le premier prix est {premier}");
}
