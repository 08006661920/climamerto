package ar.climamerto;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.content.SharedPreferences;
import android.net.Uri;
import android.os.Bundle;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.Scanner;
import org.json.JSONObject;

/** When the app opens, tells the user if GitHub has a newer version. */
public class Aviso {
    static final String REPO = "08006661920/climamerto";
    static final long UN_DIA = 24 * 60 * 60 * 1000L;

    /** Called by MainActivity.onCreate; the hook is in codigo.py. */
    public static void revisar(Activity app, Bundle estado) {
        if (estado != null) return; // Android rebuilt the screen (rotation, for example).
        new Thread(() -> consultar(app)).start();
    }

    private static void consultar(Activity app) {
        try {
            SharedPreferences memoria = app.getSharedPreferences("aviso", 0);
            long ahora = System.currentTimeMillis();
            // Absolute value, so a wrong clock can't silence it forever.
            if (Math.abs(ahora - memoria.getLong("ultimo", 0)) < UN_DIA) return;

            String nueva = ultimaVersion();
            String actual = app.getPackageManager().getPackageInfo(app.getPackageName(), 0).versionName;
            memoria.edit().putLong("ultimo", ahora).apply();
            if (esMayor(nueva, actual)) app.runOnUiThread(() -> mostrar(app, nueva));
        } catch (Exception e) {
            // No internet or no releases yet: the app carries on as usual.
        }
    }

    private static String ultimaVersion() throws Exception {
        URL url = new URL("https://api.github.com/repos/" + REPO + "/releases/latest");
        HttpURLConnection con = (HttpURLConnection) url.openConnection();
        con.setRequestProperty("User-Agent", "Climamerto");
        con.setConnectTimeout(10000);
        con.setReadTimeout(10000);
        try (InputStream in = con.getInputStream();
                Scanner texto = new Scanner(in, "UTF-8").useDelimiter("\\A")) {
            return new JSONObject(texto.next()).getString("tag_name").replaceFirst("^v", "");
        } finally {
            con.disconnect();
        }
    }

    /** Compares number by number: 1.10.0 is newer than 1.9.0. */
    static boolean esMayor(String a, String b) {
        String[] x = a.split("\\."), y = b.split("\\.");
        for (int i = 0; i < Math.max(x.length, y.length); i++) {
            int m = i < x.length ? Integer.parseInt(x[i]) : 0;
            int n = i < y.length ? Integer.parseInt(y[i]) : 0;
            if (m != n) return m > n;
        }
        return false;
    }

    private static void mostrar(Activity app, String version) {
        if (app.isFinishing() || app.isDestroyed()) return;
        Uri apk = Uri.parse("https://github.com/" + REPO + "/releases/latest/download/climamerto.apk");
        new AlertDialog.Builder(app)
                .setTitle("Hay versión nueva, boludo")
                .setMessage("Salió la " + version + ". Bajala, abrila y tocá Actualizar.")
                .setPositiveButton("Bajar", (d, b) -> {
                    try {
                        app.startActivity(new Intent(Intent.ACTION_VIEW, apk));
                    } catch (android.content.ActivityNotFoundException e) {
                        // No browser: nothing to download it with.
                    }
                })
                .setNegativeButton("Después", null)
                .show();
    }
}
