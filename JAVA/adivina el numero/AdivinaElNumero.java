import java.util.Random;
import java.util.Scanner;

public class AdivinaElNumero {
        public static void main(String[] args) {
        Scanner scan = new Scanner(System.in);
        Random rand = new Random();
        
        int numero_secreto = rand.nextInt(100) + 1;
        int intento = 0;
        int intentos = 0;
        while (intento != numero_secreto) {
        System.err.println("Ingresa 1 numero: ");
        intento = scan.nextInt();
        
        if (intento < numero_secreto) {
            System.out.println("Numero muy bajo");
            intentos++;
        }else if (intento > numero_secreto) {
            System.out.println("Numero muy alto");
            intentos++;
        }
        else {
            System.out.println("Es ese\nConseguido en: " + (intentos) + " intentos");
            }
        }
        int puntos = 0;
        if (intentos == 1) {
            puntos = 100;
        } else if (intentos <= 2){
            puntos = 75;
        } else if (intentos <= 5){
            puntos = 50;
        } else if (intentos <= 10){
            puntos = 25;
        } else if (intentos <= 15){
            puntos = 10;
        } else{
            puntos = 5;
        }
        System.out.println("Tienes " + (puntos) + " en esta ronda" );
        scan.close();
    }
}