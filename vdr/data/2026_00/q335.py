"""Q335 transcendental basis constants at 100+ digit precision."""

from vdr.core import VDR
from vdr.data._node import _Node

_D = 34996011596528190789960035633881941845650710894291398982812329702559247987190014771576210832368861184
_D2 = _D * 2  # 69992023193056381579920071267763883691301421788582797965624659405118495974380029543152421664737722368
_D4 = _D * 4  # 139984046386112763159840142535527767382602843577165595931249318810236991948760059086304843329475444736
_Dh = _D // 2  # 17498005798264095394980017816940970922825355447145699491406164851279623993595007385788105416184430592
_D8 = _D * 8  # 279968092772225526319680285071055534765205687154331191862498637620473983897520118172609686658950889472
_Dq = _D // 4  # 8749002899132047697490008908470485461412677723572849745703082425639811996797503692894052708092215296
_Dqq = _D // 8  # 4374501449566023848745004454235242730706338861786424872851541212819905998398751846447026354046107648

pi = _Node(
    vdr=VDR(109943212936596175505913298521620533097335915961174408408712911656578469374718859347550214371967627157, _D),
    key="geom_pi_v0", canonical="geom_pi", version=0,
    topic="geom", term="pi", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G1", "phys24": "pi_f"},
)

e_euler = _Node(
    vdr=VDR(5945563899461537580879060172541086182227639250816810831871712446804466471439869810281971882639988691, 2187250724783011924372502227117621365353169430893212436425770606409952999199375923223513177023053824),
    key="geom_e_euler_v0", canonical="geom_e_euler", version=0,
    topic="geom", term="e_euler", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G2", "phys24": "e_f"},
)

ln2 = _Node(
    vdr=VDR(48514773537953331556699584584828624926234404478840896710102416707062925979128257345653169777835518667, _D2),
    key="geom_ln2_v0", canonical="geom_ln2", version=0,
    topic="geom", term="ln2", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G3", "phys24": "ln2_f"},
)

sqrt2 = _Node(
    vdr=VDR(49491834228776278184956125696820890771744969197585208765758758088799687892174679424301140747386737753, _D),
    key="geom_sqrt2_v0", canonical="geom_sqrt2", version=0,
    topic="geom", term="sqrt2", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G4", "phys24": "sqrt2_f"},
)

sqrt3 = _Node(
    vdr=VDR(60614870147456447617288330876079848321480578590871232358831957736599382843398903696571176392904895077, _D),
    key="geom_sqrt3_v0", canonical="geom_sqrt3", version=0,
    topic="geom", term="sqrt3", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G5", "phys24": "sqrt3_f"},
)

sqrt5 = _Node(
    vdr=VDR(156506921742415955629073428753920319855839958763030979672136303700342980177725995879548801953564656455, _D2),
    key="geom_sqrt5_v0", canonical="geom_sqrt5", version=0,
    topic="geom", term="sqrt5", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G6", "phys24": "sqrt5_f"},
)

sqrt7 = _Node(
    vdr=VDR(11573842945443259610652004805258341789445104137721405775621439469664603321121246379304425715331940645, _Dqq),
    key="geom_sqrt7_v0", canonical="geom_sqrt7", version=0,
    topic="geom", term="sqrt7", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G7", "phys24": "sqrt7_f"},
)

golden_ratio = _Node(
    vdr=VDR(28312368116934042151124187502710525443392672568951722204720120388182684519013253177837652952287797353, _Dh),
    key="geom_golden_ratio_v0", canonical="geom_golden_ratio", version=0,
    topic="geom", term="golden_ratio", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G8", "phys24": "phi_f"},
)

zeta3 = _Node(
    vdr=VDR(5258399665332490754470168794391323590883045765070909702157263123647474909261642048028162033085117605, _Dqq),
    key="geom_zeta3_v0", canonical="geom_zeta3", version=0,
    topic="geom", term="zeta3", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G9", "phys24": "zeta3_f"},
)

zeta5 = _Node(
    vdr=VDR(72576671487518636549061590533542457287978428544763113598602740326685645428855657003519154452098433211, _D2),
    key="geom_zeta5_v0", canonical="geom_zeta5", version=0,
    topic="geom", term="zeta5", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G10", "phys24": "zeta5_f"},
)

pi_squared = _Node(
    vdr=VDR(86349197518417215850534705935543346292365169267374313500359044054441174219474549995586922953208571997, _Dq),
    key="geom_pi_squared_v0", canonical="geom_pi_squared", version=0,
    topic="geom", term="pi_squared", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G11", "phys24": "pi2_f"},
)

zeta2 = _Node(
    vdr=VDR(115132263357889621134046274580724461723153559023165751333812058739254898959299399994115897270944762663, _D2),
    key="geom_zeta2_v0", canonical="geom_zeta2", version=0,
    topic="geom", term="zeta2", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335", notes="zeta(2) = pi^2/6",
    legacy_refs={"data4": "G12", "phys24": "zeta2_f"},
)

r2 = _Node(
    vdr=VDR(109943212936596175505913298521620533097335915961174408408712911656578469374718859347550214371967627157, _D4),
    key="geom_r2_v0", canonical="geom_r2", version=0,
    topic="geom", term="r2", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335", notes="R2 = pi/4. The universal geometric remainder.",
    legacy_refs={"data4": "G13", "phys24": "R2_f"},
)

r4 = _Node(
    vdr=VDR(86349197518417215850534705935543346292365169267374313500359044054441174219474549995586922953208571997, _D8),
    key="geom_r4_v0", canonical="geom_r4", version=0,
    topic="geom", term="r4", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335", notes="R4 = pi^2/32",
    legacy_refs={"data4": "G14", "phys24": "R4_f"},
)

two_pi = _Node(
    vdr=VDR(109943212936596175505913298521620533097335915961174408408712911656578469374718859347550214371967627157, _Dh),
    key="geom_two_pi_v0", canonical="geom_two_pi", version=0,
    topic="geom", term="two_pi", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G15", "phys24": "twopi_f"},
)

zeta7 = _Node(
    vdr=VDR(70576406009217185140477287997534501576465097090915039072079935823330498368871276340729511665245547897, _D2),
    key="geom_zeta7_v0", canonical="geom_zeta7", version=0,
    topic="geom", term="zeta7", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G16", "phys24": "zeta7_f"},
)

zeta9 = _Node(
    vdr=VDR(70132594670320295983139855937304501893252881833203086513273190166429397615458038473270078404250783123, _D2),
    key="geom_zeta9_v0", canonical="geom_zeta9", version=0,
    topic="geom", term="zeta9", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G17", "phys24": "zeta9_f"},
)

li4_half = _Node(
    vdr=VDR(36219406486600619537883622883703292936779255100080725994962678520983767482244581297270363585520219323, _D2),
    key="geom_li4_half_v0", canonical="geom_li4_half", version=0,
    topic="geom", term="li4_half", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G18", "phys24": "li4_f"},
)

li5_half = _Node(
    vdr=VDR(8895996283422042541576509293790732160731405904215574688380818756597592758602253037823861613329592825, _Dh),
    key="geom_li5_half_v0", canonical="geom_li5_half", version=0,
    topic="geom", term="li5_half", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G19", "phys24": "li5_f"},
)

li6_half = _Node(
    vdr=VDR(17641328387304874801381408583054604271851276690523779976614433426175564909777356154156741408936184349, _D),
    key="geom_li6_half_v0", canonical="geom_li6_half", version=0,
    topic="geom", term="li6_half", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G20", "phys24": "li6_f"},
)

li7_half = _Node(
    vdr=VDR(35137014959475068515954957014616125661516964672001297075936753763641708154735402197723626031134809681, _D2),
    key="geom_li7_half_v0", canonical="geom_li7_half", version=0,
    topic="geom", term="li7_half", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G21", "phys24": "li7_f"},
)

catalan = _Node(
    vdr=VDR(64110285111693582641294563817927086726382757371148180987419195376360958765615024299223500526530512841, _D2),
    key="geom_catalan_v0", canonical="geom_catalan", version=0,
    topic="geom", term="catalan", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G22", "phys24": "cat_f"},
)

e_to_pi = _Node(
    vdr=VDR(1619663895456875537109657111692739211478931048048038025064408441944407978010684548404551575192727763397, _D2),
    key="geom_e_to_pi_v0", canonical="geom_e_to_pi", version=0,
    topic="geom", term="e_to_pi", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G23", "phys24": "epi_f"},
)

ln3 = _Node(
    vdr=VDR(76894096788635086096158790585166115140009649181250777410832538562395270797691729322128736655820466233, _D2),
    key="geom_ln3_v0", canonical="geom_ln3", version=0,
    topic="geom", term="ln3", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G24", "phys24": "ln3_f"},
)

ln5 = _Node(
    vdr=VDR(112647815694871799155432631259623524245586803429977893615314774516410370135500048646041895614334987799, _D2),
    key="geom_ln5_v0", canonical="geom_ln5", version=0,
    topic="geom", term="ln5", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G25", "phys24": "ln5_f"},
)

elliptic_k_quarter = _Node(
    vdr=VDR(29497269482936561667384115902142876032840145833256810808222626759184797693582415354332848438406428643, _Dh),
    key="geom_elliptic_k_quarter_v0", canonical="geom_elliptic_k_quarter", version=0,
    topic="geom", term="elliptic_k_quarter", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G26", "phys24": "K_quarter_f"},
)

elliptic_k_half = _Node(
    vdr=VDR(32442609453834037406334251345920722538607528378468492808399656438544441900231539796442492367427122535, _Dh),
    key="geom_elliptic_k_half_v0", canonical="geom_elliptic_k_half", version=0,
    topic="geom", term="elliptic_k_half", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G27", "phys24": "K_half_f"},
)

elliptic_k_threequarter = _Node(
    vdr=VDR(150938893215984029553377685418519737141065147186163571808125275365154423280994971525495673821397923285, _D2),
    key="geom_elliptic_k_threequarter_v0", canonical="geom_elliptic_k_threequarter", version=0,
    topic="geom", term="elliptic_k_threequarter", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G28", "phys24": "K_3qtr_f"},
)

elliptic_e_quarter = _Node(
    vdr=VDR(12838831123877368064013945271447830958308547275690547363031262057808594572987589127687050501245929299, _Dq),
    key="geom_elliptic_e_quarter_v0", canonical="geom_elliptic_e_quarter", version=0,
    topic="geom", term="elliptic_e_quarter", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G29", "phys24": "E_quarter_f"},
)

elliptic_e_half = _Node(
    vdr=VDR(47267148923924294173526422386642754325117744027014376590973077574621303843398433699128985375654019221, _D),
    key="geom_elliptic_e_half_v0", canonical="geom_elliptic_e_half", version=0,
    topic="geom", term="elliptic_e_half", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G30", "phys24": "E_half_f"},
)

elliptic_e_threequarter = _Node(
    vdr=VDR(21191065392415586926884692091872616184671432283407139721137506477831966374833690041604614168212665883, _Dh),
    key="geom_elliptic_e_threequarter_v0", canonical="geom_elliptic_e_threequarter", version=0,
    topic="geom", term="elliptic_e_threequarter", level=0,
    source="Q335 basis (100+ digits)", unit="dimensionless", digits=100,
    section="Q335",
    legacy_refs={"data4": "G31", "phys24": "E_3qtr_f"},
)

ALL = [
    pi, e_euler, ln2, sqrt2, sqrt3, sqrt5, sqrt7, golden_ratio,
    zeta3, zeta5, pi_squared, zeta2, r2, r4, two_pi,
    zeta7, zeta9, li4_half, li5_half, li6_half, li7_half,
    catalan, e_to_pi, ln3, ln5,
    elliptic_k_quarter, elliptic_k_half, elliptic_k_threequarter,
    elliptic_e_quarter, elliptic_e_half, elliptic_e_threequarter,
]

