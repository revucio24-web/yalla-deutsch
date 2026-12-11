export type DialogChoice = { id: string; text: string; translationAr: string };
export type DialogTurn = {
  id: string;
  prompt: string;
  promptAr: string;
  speaker: string;
  choices: DialogChoice[];
  answerId: string;
};
export type DialogScenario = {
  id: string;
  level: 'A1' | 'A2' | 'B1';
  title: string;
  titleAr: string;
  description: string;
  descriptionAr: string;
  icon: string;
  turns: DialogTurn[];
};
export type DialogAttempt = { attempts: number; bestScore: number; completed: boolean };
export type DialogTrainerProgress = Record<string, DialogAttempt>;

export const dialogScenarios: DialogScenario[] = [
  {
    id: 'cafe', level: 'A1', title: 'Im Café', titleAr: 'في المقهى', icon: '☕',
    description: 'Bestelle einen Tee und bezahle freundlich.',
    descriptionAr: 'اطلب الشاي وادفع بطريقة مهذبة.',
    turns: [
      {
        id: 'drink', speaker: 'Kellnerin', prompt: 'Guten Tag! Was möchten Sie trinken?',
        promptAr: 'مرحباً! ماذا تودّ أن تشرب؟', answerId: 'tea',
        choices: [
          { id: 'tea', text: 'Einen Tee, bitte.', translationAr: 'شايًا من فضلك.' },
          { id: 'name', text: 'Ich heiße Samir.', translationAr: 'اسمي سمير.' },
          { id: 'station', text: 'Wo ist der Bahnhof?', translationAr: 'أين محطة القطار؟' },
        ],
      },
      {
        id: 'sugar', speaker: 'Kellnerin', prompt: 'Möchten Sie Milch und Zucker?',
        promptAr: 'هل تريد الحليب والسكر؟', answerId: 'no-thanks',
        choices: [
          { id: 'no-thanks', text: 'Nein, danke.', translationAr: 'لا، شكراً.' },
          { id: 'bread', text: 'Zwei Brötchen, bitte.', translationAr: 'قطعتان من الخبز، من فضلك.' },
          { id: 'tomorrow', text: 'Morgen fahre ich nach Berlin.', translationAr: 'سأسافر إلى برلين غداً.' },
        ],
      },
      {
        id: 'pay', speaker: 'Kellnerin', prompt: 'Das macht 3 Euro. Bitte schön.',
        promptAr: 'المبلغ 3 يورو. تفضّل.', answerId: 'here-you-are',
        choices: [
          { id: 'here-you-are', text: 'Bitte schön.', translationAr: 'تفضّل.' },
          { id: 'good-morning', text: 'Guten Morgen! Wie geht es Ihnen?', translationAr: 'صباح الخير! كيف حالك؟' },
          { id: 'later', text: 'Ich war gestern hier.', translationAr: 'كنت هنا أمس.' },
        ],
      },
    ],
  },
  {
    id: 'bakery', level: 'A1', title: 'Beim Bäcker', titleAr: 'في المخبز', icon: '🥨',
    description: 'Kaufe Brötchen und frage nach dem Preis.',
    descriptionAr: 'اشترِ الخبز واسأل عن السعر.',
    turns: [
      {
        id: 'order', speaker: 'Verkäufer', prompt: 'Guten Morgen! Was darf es sein?',
        promptAr: 'صباح الخير! ماذا تريد؟', answerId: 'rolls',
        choices: [
          { id: 'rolls', text: 'Zwei Brötchen, bitte.', translationAr: 'قطعتان من الخبز، من فضلك.' },
          { id: 'weather', text: 'Heute ist das Wetter schön.', translationAr: 'الطقس جميل اليوم.' },
          { id: 'name', text: 'Mein Name ist Lina.', translationAr: 'اسمي لينا.' },
        ],
      },
      {
        id: 'croissant', speaker: 'Verkäufer', prompt: 'Möchten Sie noch ein Croissant?',
        promptAr: 'هل تريد كرواسوناً أيضاً؟', answerId: 'no-croissant',
        choices: [
          { id: 'bus', text: 'Wann fährt der Bus?', translationAr: 'متى تنطلق الحافلة؟' },
          { id: 'no-croissant', text: 'Nein, danke.', translationAr: 'لا، شكراً.' },
          { id: 'family', text: 'Meine Schwester ist zu Hause.', translationAr: 'أختي في المنزل.' },
        ],
      },
      {
        id: 'price', speaker: 'Verkäufer', prompt: 'Das macht 1 Euro 60.',
        promptAr: 'المبلغ يورو وستون سنتاً.', answerId: 'payment',
        choices: [
          { id: 'address', text: 'Ich wohne in der Gartenstraße.', translationAr: 'أسكن في شارع الحديقة.' },
          { id: 'appointment', text: 'Der Termin ist um zehn Uhr.', translationAr: 'الموعد الساعة العاشرة.' },
          { id: 'payment', text: 'Hier, bitte.', translationAr: 'تفضّل.' },
        ],
      },
    ],
  },
  {
    id: 'supermarket', level: 'A2', title: 'Im Supermarkt', titleAr: 'في المتجر', icon: '🛒',
    description: 'Antworte an der Kasse und bezahle mit Karte.',
    descriptionAr: 'أجب عند صندوق الدفع وادفع بالبطاقة.',
    turns: [
      {
        id: 'bag', speaker: 'Kassierer', prompt: 'Brauchen Sie eine Tüte?',
        promptAr: 'هل تحتاج إلى كيس؟', answerId: 'own-bag',
        choices: [
          { id: 'own-bag', text: 'Nein, danke. Ich habe einen Beutel.', translationAr: 'لا، شكراً. لدي حقيبة.' },
          { id: 'bus', text: 'Ich nehme den Bus um acht Uhr.', translationAr: 'سأستقل الحافلة الساعة الثامنة.' },
          { id: 'bread', text: 'Das Brot ist sehr lecker.', translationAr: 'الخبز لذيذ جداً.' },
        ],
      },
      {
        id: 'payment', speaker: 'Kassierer', prompt: 'Das macht 12 Euro 50.',
        promptAr: 'المبلغ 12 يورو و50 سنتاً.', answerId: 'card',
        choices: [
          { id: 'doctor', text: 'Ich brauche einen Termin beim Arzt.', translationAr: 'أحتاج إلى موعد عند الطبيب.' },
          { id: 'card', text: 'Ich zahle mit Karte.', translationAr: 'سأدفع بالبطاقة.' },
          { id: 'train', text: 'Der Zug fährt um halb neun.', translationAr: 'ينطلق القطار الساعة الثامنة والنصف.' },
        ],
      },
      {
        id: 'receipt', speaker: 'Kassierer', prompt: 'Möchten Sie den Kassenbon?',
        promptAr: 'هل تريد الإيصال؟', answerId: 'receipt-yes',
        choices: [
          { id: 'receipt-yes', text: 'Ja, bitte.', translationAr: 'نعم، من فضلك.' },
          { id: 'work', text: 'Ich arbeite am Montag.', translationAr: 'أعمل يوم الاثنين.' },
          { id: 'goodbye', text: 'Wo kann ich hier schlafen?', translationAr: 'أين يمكنني النوم هنا؟' },
        ],
      },
    ],
  },
  {
    id: 'bahnhof', level: 'A2', title: 'Am Bahnhof', titleAr: 'في محطة القطار', icon: '🚉',
    description: 'Kaufe eine Fahrkarte und frage nach dem Gleis.',
    descriptionAr: 'اشترِ تذكرة واسأل عن الرصيف.',
    turns: [
      {
        id: 'destination', speaker: 'Verkäuferin', prompt: 'Guten Tag! Wohin möchten Sie fahren?',
        promptAr: 'مرحباً! إلى أين تريد أن تسافر؟', answerId: 'berlin',
        choices: [
          { id: 'berlin', text: 'Nach Berlin, hin und zurück, bitte.', translationAr: 'إلى برلين، ذهاباً وعودة، من فضلك.' },
          { id: 'bread', text: 'Zwei Brötchen, bitte.', translationAr: 'قطعتان من الخبز، من فضلك.' },
          { id: 'weather', text: 'Heute ist das Wetter schön.', translationAr: 'الطقس جميل اليوم.' },
        ],
      },
      {
        id: 'platform', speaker: 'Verkäuferin', prompt: 'Bitte schön. Möchten Sie noch etwas wissen?',
        promptAr: 'تفضّل. هل تريد أن تعرف شيئاً آخر؟', answerId: 'platform',
        choices: [
          { id: 'platform', text: 'Von welchem Gleis fährt der Zug?', translationAr: 'من أي رصيف ينطلق القطار؟' },
          { id: 'coffee', text: 'Einen Kaffee, bitte.', translationAr: 'قهوة، من فضلك.' },
          { id: 'tomorrow', text: 'Morgen fahre ich nach Berlin.', translationAr: 'سأسافر إلى برلين غداً.' },
        ],
      },
      {
        id: 'price', speaker: 'Verkäuferin', prompt: 'Das macht 24 Euro. Bitte schön.',
        promptAr: 'المبلغ 24 يورو. تفضّل.', answerId: 'payment',
        choices: [
          { id: 'payment', text: 'Hier, bitte.', translationAr: 'تفضّل.' },
          { id: 'ticket', text: 'Ich brauche eine Fahrkarte.', translationAr: 'أحتاج إلى تذكرة.' },
          { id: 'goodbye', text: 'Auf Wiedersehen!', translationAr: 'إلى اللقاء!' },
        ],
      },
    ],
  },
  {
    id: 'reklamation', level: 'B1', title: 'Etwas reklamieren', titleAr: 'الاعتراض على منتج', icon: '🔧',
    description: 'Bringe den defekten Toaster zurück und bitte höflich um Umtausch.',
    descriptionAr: 'أعد جهاز تحميص الخبز المعطّل واطلب استبداله بأدب.',
    turns: [
      {
        id: 'problem', speaker: 'Verkäufer', prompt: 'Guten Tag! Was kann ich für Sie tun?',
        promptAr: 'مرحباً! كيف يمكنني مساعدتك؟', answerId: 'problem',
        choices: [
          { id: 'problem', text: 'Ich möchte etwas reklamieren: Mein Toaster ist kaputtgegangen, obwohl ich ihn kaum benutzt habe.', translationAr: 'أودّ الاعتراض على منتج: تعطّل جهاز تحميص الخبز مع أنني بالكاد استخدمته.' },
          { id: 'coffee', text: 'Einen Kaffee, bitte.', translationAr: 'قهوة، من فضلك.' },
          { id: 'weather', text: 'Heute ist das Wetter schön.', translationAr: 'الطقس جميل اليوم.' },
        ],
      },
      {
        id: 'receipt', speaker: 'Verkäufer', prompt: 'Haben Sie den Kassenbon dabei?',
        promptAr: 'هل لديك الإيصال؟', answerId: 'receipt',
        choices: [
          { id: 'receipt', text: 'Ja, hier ist der Kassenbon.', translationAr: 'نعم، هذا هو الإيصال.' },
          { id: 'ticket', text: 'Ich brauche eine Fahrkarte.', translationAr: 'أحتاج إلى تذكرة.' },
          { id: 'tomorrow', text: 'Morgen fahre ich nach Berlin.', translationAr: 'سأسافر إلى برلين غداً.' },
        ],
      },
      {
        id: 'exchange', speaker: 'Verkäufer', prompt: 'Möchten Sie das Geld zurück oder einen neuen Toaster?',
        promptAr: 'هل تريد استرداد المال أم جهاز تحميص خبز جديد؟', answerId: 'exchange',
        choices: [
          { id: 'exchange', text: 'Ich würde den Toaster gern umtauschen.', translationAr: 'أودّ استبدال جهاز تحميص الخبز.' },
          { id: 'coffee', text: 'Einen Kaffee, bitte.', translationAr: 'قهوة، من فضلك.' },
          { id: 'goodbye', text: 'Auf Wiedersehen!', translationAr: 'إلى اللقاء!' },
        ],
      },
    ],
  },
  {
    id: 'arzttermin', level: 'B1', title: 'Einen Arzttermin vereinbaren', titleAr: 'تحديد موعد عند الطبيب', icon: '📞',
    description: 'Rufe in der Praxis an und vereinbare einen Termin.',
    descriptionAr: 'اتصل بالعيادة وحدّد موعداً.',
    turns: [
      {
        id: 'reason', speaker: 'Sprechstundenhilfe', prompt: 'Praxis Dr. Weber, guten Tag! Was kann ich für Sie tun?',
        promptAr: 'عيادة الدكتور فيبر، مرحباً! كيف يمكنني مساعدتك؟', answerId: 'appointment',
        choices: [
          { id: 'appointment', text: 'Ich würde gern einen Termin vereinbaren, weil ich starke Kopfschmerzen habe.', translationAr: 'أودّ تحديد موعد لأن لدي صداعاً شديداً.' },
          { id: 'coffee', text: 'Einen Kaffee, bitte.', translationAr: 'قهوة، من فضلك.' },
          { id: 'ticket', text: 'Ich brauche eine Fahrkarte.', translationAr: 'أحتاج إلى تذكرة.' },
        ],
      },
      {
        id: 'time', speaker: 'Sprechstundenhilfe', prompt: 'Passt es Ihnen am Dienstag um zehn Uhr?',
        promptAr: 'هل يناسبك يوم الثلاثاء الساعة العاشرة؟', answerId: 'yes',
        choices: [
          { id: 'yes', text: 'Ja, Dienstag um zehn Uhr passt mir gut.', translationAr: 'نعم، يوم الثلاثاء الساعة العاشرة يناسبني.' },
          { id: 'weather', text: 'Heute ist das Wetter schön.', translationAr: 'الطقس جميل اليوم.' },
          { id: 'bread', text: 'Zwei Brötchen, bitte.', translationAr: 'قطعتان من الخبز، من فضلك.' },
        ],
      },
      {
        id: 'address', speaker: 'Sprechstundenhilfe', prompt: 'Gibt es noch etwas?',
        promptAr: 'هل هناك شيء آخر؟', answerId: 'address',
        choices: [
          { id: 'address', text: 'Könnten Sie mir bitte die Adresse sagen?', translationAr: 'هل يمكنك أن تخبرني بالعنوان من فضلك؟' },
          { id: 'coffee', text: 'Einen Kaffee, bitte.', translationAr: 'قهوة، من فضلك.' },
          { id: 'ticket', text: 'Ich brauche eine Fahrkarte.', translationAr: 'أحتاج إلى تذكرة.' },
        ],
      },
    ],
  },
  {
    id: 'krankmeldung', level: 'B1', title: 'Sich krankmelden', titleAr: 'الإبلاغ عن المرض', icon: '🤒',
    description: 'Rufe deinen Arbeitgeber an und melde dich krank.',
    descriptionAr: 'اتصل بصاحب العمل وأبلغ عن مرضك.',
    turns: [
      {
        id: 'sick', speaker: 'Chef', prompt: 'Guten Morgen! Was gibt es?',
        promptAr: 'صباح الخير! ما الأمر؟', answerId: 'sick',
        choices: [
          { id: 'sick', text: 'Es tut mir leid, aber ich bin heute krank und kann nicht zur Arbeit kommen.', translationAr: 'عذراً، لكنني مريض اليوم ولا أستطيع الحضور إلى العمل.' },
          { id: 'coffee', text: 'Einen Kaffee, bitte.', translationAr: 'قهوة، من فضلك.' },
          { id: 'ticket', text: 'Ich brauche eine Fahrkarte.', translationAr: 'أحتاج إلى تذكرة.' },
        ],
      },
      {
        id: 'symptoms', speaker: 'Chef', prompt: 'Was fehlt Ihnen denn?',
        promptAr: 'ما الذي يؤلمك؟', answerId: 'symptoms',
        choices: [
          { id: 'symptoms', text: 'Ich habe Fieber und starke Kopfschmerzen und muss bis Freitag im Bett bleiben.', translationAr: 'لدي حمّى وصداع شديد ويجب أن أبقى في الفراش حتى يوم الجمعة.' },
          { id: 'weather', text: 'Heute ist das Wetter schön.', translationAr: 'الطقس جميل اليوم.' },
          { id: 'bread', text: 'Zwei Brötchen, bitte.', translationAr: 'قطعتان من الخبز، من فضلك.' },
        ],
      },
      {
        id: 'substitute', speaker: 'Chef', prompt: 'Wer übernimmt Ihre Aufgaben, solange Sie krank sind?',
        promptAr: 'من سيتولى مهامك أثناء مرضك؟', answerId: 'substitute',
        choices: [
          { id: 'substitute', text: 'Könnte Herr Meyer mich bitte vertreten?', translationAr: 'هل يمكن للسيد ماير أن يحلّ محلّي من فضلك؟' },
          { id: 'coffee', text: 'Einen Kaffee, bitte.', translationAr: 'قهوة، من فضلك.' },
          { id: 'ticket', text: 'Ich brauche eine Fahrkarte.', translationAr: 'أحتاج إلى تذكرة.' },
        ],
      },
    ],
  },
];

export function emptyDialogTrainerProgress(): DialogTrainerProgress {
  return {};
}

export function sanitizeDialogTrainerProgress(value: unknown): DialogTrainerProgress {
  if (typeof value !== 'object' || value === null || Array.isArray(value)) return emptyDialogTrainerProgress();
  const source = value as Record<string, unknown>;
  const cleaned: DialogTrainerProgress = {};
  for (const scenario of dialogScenarios) {
    const entry = source[scenario.id];
    if (typeof entry !== 'object' || entry === null || Array.isArray(entry)) continue;
    const item = entry as Record<string, unknown>;
    const attempts = typeof item.attempts === 'number' && Number.isFinite(item.attempts)
      ? Math.min(1_000_000, Math.max(0, Math.floor(item.attempts))) : 0;
    const bestScore = typeof item.bestScore === 'number' && Number.isFinite(item.bestScore)
      ? Math.min(scenario.turns.length, Math.max(0, Math.floor(item.bestScore))) : 0;
    const completed = item.completed === true;
    if (attempts > 0 || bestScore > 0 || completed) cleaned[scenario.id] = { attempts, bestScore, completed };
  }
  return cleaned;
}

export function recordDialogAttempt(
  progress: DialogTrainerProgress,
  scenarioId: string,
  score: number,
): DialogTrainerProgress {
  const scenario = dialogScenarios.find((item) => item.id === scenarioId);
  if (!scenario) return progress;
  const previous = sanitizeDialogTrainerProgress(progress)[scenarioId] ?? { attempts: 0, bestScore: 0, completed: false };
  const safeScore = Number.isFinite(score) ? Math.min(scenario.turns.length, Math.max(0, Math.floor(score))) : 0;
  return {
    ...progress,
    [scenarioId]: {
      attempts: Math.min(1_000_000, previous.attempts + 1),
      bestScore: Math.max(previous.bestScore, safeScore),
      completed: true,
    },
  };
}
