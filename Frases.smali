# Elige el grupo de frases según la sensación térmica y la humedad.
# Umbrales: calor >= 32 (0x20), húmedo >= 26 (0x1a) con 75 % (0x4b), frío <= 8.
.class public final Lar/climita/app/Frases;
.super Ljava/lang/Object;

.method public static termica(Lar/climita/app/Weather;)I
    .registers 2
    invoke-virtual {p0}, Lar/climita/app/Weather;->getFeels()Ljava/lang/Integer;
    move-result-object v0
    if-nez v0, :hay
    # Sin sensación térmica, la temperatura común.
    invoke-virtual {p0}, Lar/climita/app/Weather;->getTemperature()I
    move-result v0
    return v0
    :hay
    invoke-virtual {v0}, Ljava/lang/Integer;->intValue()I
    move-result v0
    return v0
.end method

.method public static grupo(Lar/climita/app/Weather;)Ljava/lang/String;
    .registers 5
    invoke-virtual {p0}, Lar/climita/app/Weather;->getAppearanceKey()Ljava/lang/String;
    move-result-object v0
    # Con lluvia, tormenta, nieve o niebla manda el clima, no la temperatura.
    const-string v1, "rain storm snow fog"
    invoke-virtual {v1, v0}, Ljava/lang/String;->contains(Ljava/lang/CharSequence;)Z
    move-result v1
    if-nez v1, :fin

    invoke-static {p0}, Lar/climita/app/Frases;->termica(Lar/climita/app/Weather;)I
    move-result v1
    const/16 v2, 0x20
    if-lt v1, v2, :no_calor
    const-string v0, "calor"
    return-object v0

    :no_calor
    const/16 v2, 0x8
    if-gt v1, v2, :no_frio
    const-string v0, "frio"
    return-object v0

    :no_frio
    const/16 v2, 0x1a
    if-lt v1, v2, :fin
    invoke-virtual {p0}, Lar/climita/app/Weather;->getHumidity()Ljava/lang/Integer;
    move-result-object v2
    if-eqz v2, :fin
    invoke-virtual {v2}, Ljava/lang/Integer;->intValue()I
    move-result v2
    const/16 v3, 0x4b
    if-lt v2, v3, :fin
    const-string v0, "humedo"

    :fin
    return-object v0
.end method

# Cambia {t} por la sensación térmica.
.method public static completar(Ljava/lang/String;Lar/climita/app/Weather;)Ljava/lang/String;
    .registers 4
    invoke-static {p1}, Lar/climita/app/Frases;->termica(Lar/climita/app/Weather;)I
    move-result v0
    invoke-static {v0}, Ljava/lang/String;->valueOf(I)Ljava/lang/String;
    move-result-object v0
    const-string v1, "{t}"
    invoke-virtual {p0, v1, v0}, Ljava/lang/String;->replace(Ljava/lang/CharSequence;Ljava/lang/CharSequence;)Ljava/lang/String;
    move-result-object v0
    return-object v0
.end method
