fn le_plus_grand(liste: &Vec<u32>) -> &u32 {
    let mut meilleur = 0;
    for i in 0..liste.len() {
        if liste[i] > liste[meilleur] {
            meilleur = i;
        }
    }
    &liste[meilleur]
}

fn main() {
    let sauts: Vec<u32> = vec![112, 139, 125];
    let record = le_plus_grand(&sauts);
    println!("Record de saut d'Option : {record} cm");
}
