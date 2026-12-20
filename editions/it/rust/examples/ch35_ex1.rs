fn quante_caraffe(bicchieri: i32, per_caraffa: i32)
    -> i32 {
    // per eccesso: anche mezza caraffa va preparata
    (bicchieri + per_caraffa - 1) / per_caraffa
}

fn main() {
    let anno_scorso = 42;
    let quest_anno = anno_scorso + anno_scorso / 4;
    println!("Bicchieri previsti: {quest_anno}");
    println!("Caraffe da preparare: {}",
        quante_caraffe(quest_anno, 8));
}
