#include <QCoreApplication>
#include <QTranslator>
#include <QFile>
#include <QJsonDocument>
#include <QJsonArray>
#include <QJsonObject>
#include <QTextStream>
int main(int argc, char **argv) {
    QCoreApplication app(argc, argv);
    if (argc != 3) return 2;
    QTranslator translator;
    if (!translator.load(QString::fromLocal8Bit(argv[1]))) return 3;
    QFile file(QString::fromLocal8Bit(argv[2]));
    if (!file.open(QIODevice::ReadOnly)) return 4;
    auto rows = QJsonDocument::fromJson(file.readAll()).array();
    int errors = 0;
    for (const auto &row : rows) {
        auto o = row.toObject();
        auto context = o["context"].toString().toUtf8();
        auto source = o["source"].toString().toUtf8();
        auto disambiguation = o["disambiguation"].toString().toUtf8();
        auto actual = translator.translate(context.constData(), source.constData(),
                                           disambiguation.isEmpty() ? nullptr : disambiguation.constData());
        if (actual != o["target"].toString()) {
            QTextStream(stderr) << "Mismatch: " << o["source"].toString() << '\n';
            ++errors;
        }
    }
    QTextStream(stdout) << "Qt lookups: " << rows.size() << ", errors: " << errors << '\n';
    return errors ? 1 : 0;
}
