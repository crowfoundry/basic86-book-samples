fn groesster(liste: &Vec<u32>) -> &u32 {
    let mut bester = 0;
    for i in 0..liste.len() {
        if liste[i] > liste[bester] {
            bester = i;
        }
    }
    &liste[bester]
}

fn main() {
    let spruenge: Vec<u32> = vec![112, 139, 125];
    let rekord = groesster(&spruenge);
    println!("Options Rekordsprung: {rekord} cm");
}
