using System;
using System.Data;
using Npgsql;

class Program {
    static void Main() {
        var conn = new NpgsqlConnection("Host=localhost;Port=5432;Database=omop_cdm_54;Username=postgres;Password=postgres");
        conn.Open();
        var cmd = new NpgsqlCommand("SELECT COUNT(*) AS total, COUNT(concept_name_cn) AS translated FROM omop_cdm_54.concept", conn);
        var reader = cmd.ExecuteReader();
        if (reader.Read()) {
            var total = reader.GetInt64(0);
            var translated = reader.IsDBNull(1) ? 0 : reader.GetInt64(1);
            Console.WriteLine($"Total: {total}, Translated: {translated}");
        }
        reader.Close();
        conn.Close();
    }
}