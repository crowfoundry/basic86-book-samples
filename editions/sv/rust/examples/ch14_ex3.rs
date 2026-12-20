fn main() {
    let regnar = false;
    let vaken = true;
    let promenad = !regnar && vaken;
    println!("Promenad: {promenad}");
    let antingen = regnar || vaken;
    println!("Regnar eller vaken: {antingen}");
}
