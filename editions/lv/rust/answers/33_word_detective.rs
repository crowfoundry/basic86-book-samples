fn main() {
    let teksts = String::from(
        "Opcija otrdienās dzenā pastnieku pa ielu",
    );
    let mut burti = 0;
    let mut patskani = 0;
    let mut vardi = 0;
    let mut iniciali = String::new();
    let mut jauns_vards = true;
    for c in teksts.chars() {
        if c == ' ' {
            jauns_vards = true;
        } else {
            burti += 1;
            if c == 'a' || c == 'e' || c == 'i'
                || c == 'o' || c == 'u' || c == 'ā'
                || c == 'ē' || c == 'ī' || c == 'ū'
                || c == 'O'
            {
                patskani += 1;
            }
            if jauns_vards {
                vardi += 1;
                iniciali.push(c);
                jauns_vards = false;
            }
        }
    }
    println!("Teksts: {teksts}");
    println!("Burti: {burti}");
    println!("Patskaņi: {patskani}");
    println!("Vārdi: {vardi}");
    println!("Pirmie burti: {iniciali}");
}
